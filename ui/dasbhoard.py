import asyncio
import flet as ft
import httpx
import json
import websockets


async def start_task(page: ft.Page, status_text: ft.Text):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post("http://localhost:8000/api/run_task")
            response.raise_for_status()
            data = response.json()
            task_id = data["task_id"]
            status_text.value = f"Tarea iniciada (ID: {task_id})..."
            page.update()
            await subscribe_websocket(page, status_text, task_id)
        except httpx.HTTPError as e:
            status_text.value = f"Error al iniciar la tarea: {e}"
            page.update()


async def subscribe_websocket(
        page: ft.Page, status_text: ft.Text, task_id: str
        ):
    ws_url = f"ws://localhost:8000/api/ws/{task_id}"
    try:
        async with websockets.connect(ws_url) as websocket:
            while True:
                try:
                    message = await websocket.recv()
                    data = json.loads(message)
                    if "progress" in data:
                        status_text.value = f"Progreso: {data['progress']}%"
                        page.update()
                    if data.get("status") == "completed":
                        status_text.value = "Tarea completada."
                        page.update()
                        break
                    if data.get("status") == "failed":
                        status_text.value = f"Tarea falló: {data.get('error')}"
                        page.update()
                        break
                except websockets.exceptions.ConnectionClosedOK:
                    break
                except websockets.exceptions.ConnectionClosedError as e:
                    status_text.value = f"Conexión cerrada: {e}"
                    page.update()
                    break
                except json.JSONDecodeError:
                    print(f"Error de JSON: {message}")
                except Exception as e:
                    status_text.value = f"Error en WebSocket: {e}"
                    page.update()
                    break
                await asyncio.sleep(0.1)
    except websockets.exceptions.ConnectionRefusedError:
        status_text.value = f"Error: No se pudo conectar a {ws_url}"
        page.update()
    except Exception as e:
        status_text.value = f"Error general en WebSocket: {e}"
        page.update()


def main(page: ft.Page):
    page.title = "Dashboard Ciberseguridad"
    status_text = ft.Text("Estado de la tarea: No iniciada")

    start_button = ft.ElevatedButton(
        "Iniciar tarea",
        on_click=lambda _: asyncio.run(start_task(page, status_text))
    )

    page.add(start_button, status_text)
    page.update()


if __name__ == "__main__":
    ft.app(target=main)

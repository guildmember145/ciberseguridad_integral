import uuid
import asyncio
from fastapi import FastAPI, APIRouter, WebSocket
from services.tasks import long_running_task, celery_app

router = APIRouter()


@router.get("/status")
async def get_status():
    return {"status": "OK"}


@router.post("/run_task")
async def run_task():
    """
    Genera un task_id único y lanza una tarea en segundo plano usando Celery.
    """
    task_id = str(uuid.uuid4())
    # Se dispara la tarea, la cual debe actualizar su estado con update_state()
    long_running_task.delay(task_id)
    return {"task_id": task_id}


@router.websocket("/ws/{task_id}")
async def websocket_progress(websocket: WebSocket, task_id: str):
    """
    Endpoint WebSocket que envía actualizaciones sobre el estado de la tarea.
    Se realiza "polling" sobre el resultado de
      Celery para enviar datos de progreso.
    """
    await websocket.accept()
    try:
        while True:
            # Se consulta el estado de la tarea usando el backend configurado
            result = celery_app.AsyncResult(task_id)
            if result.state == "PROGRESS":
                progress = result.info.get("progress", 0) if result.info else 0
                await websocket.send_json(
                    {"task_id": task_id, "progress": progress}
                    )
            elif result.state == "PENDING":
                await websocket.send_json(
                    {"task_id": task_id, "status": "PENDING"}
                    )
            elif result.state == "SUCCESS":
                await websocket.send_json(
                    {"task_id": task_id, "status": "completed"}
                    )
                break
            elif result.state == "FAILURE":
                await websocket.send_json({
                    "task_id": task_id,
                    "status": "failed",
                    "error": str(result.info)
                })
                break
            await asyncio.sleep(1)  # Intervalo de actualización
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()

app = FastAPI()
# Se asegura que el router se incluya con el prefijo /api
app.include_router(router, prefix="/api")

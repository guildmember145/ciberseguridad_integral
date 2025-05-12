import time
from celery import Celery

# Configura Celery con RabbitMQ como broker y RPC como result_backend
celery_app = Celery(
    "tasks",
    broker="amqp://guest:guest@rabbitmq//",
    backend="rpc://"
)


@celery_app.task(bind=True)
def long_running_task(self, task_id: str):
    """
    Tarea simulada que va actualizando su progreso.
    Se usa `update_state` para almacenar el progreso en el backend.
    """
    for i in range(1, 11):
        time.sleep(1)  # Simulación de trabajo
        progress = i * 10
        # Actualiza el estado de la tarea con progreso
        self.update_state(state="PROGRESS", meta={"progress": progress})
    # Retorna el resultado final
    return {"status": "completed", "result": "OK"}

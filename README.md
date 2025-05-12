
- **FastAPI** para exponer una API REST y WebSocket para notificaciones en tiempo real.
- **Celery** para gestionar tareas en segundo plano, utilizando **RabbitMQ** como broker.
- **Flet** para la creación de un dashboard frontal que permite disparar tareas y visualizar su progreso en tiempo real.

La arquitectura del proyecto se ha desarrollado siguiendo los principios SOLID, DRY, KISS y YAGNI, además de buenas prácticas de seguridad.

---

## Características

- **API REST**: Endpoints para estado (`/api/status`) y para iniciar tareas (`/api/run_task`).
- **WebSocket**: Endpoint (`/api/ws/{task_id}`) para recibir actualizaciones en tiempo real del progreso de las tareas.
- **Tareas Asíncronas**: Uso de Celery con un backend RPC (o similar) para permitir la consulta del estado de las tareas.
- **Interface Gráfica**: Dashboard construido con Flet para iniciar las tareas y visualizar su progreso.
- **Broker de Mensajes**: Integración con RabbitMQ para la distribución y coordinación de tareas.

---

## Tecnologías y Dependencias

- Python 3.12
- FastAPI
- Uvicorn
- Celery
- RabbitMQ
- Flet
- httpx
- websockets

---
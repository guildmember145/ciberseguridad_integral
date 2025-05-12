FROM python:3.12.10-alpine3.21

# Instalar dependencias de compilación
RUN apk add --no-cache gcc musl-dev python3-dev

WORKDIR /app
COPY requirements.txt .

# Instalar dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# Actualizar la notación de licencia para pyproject.toml si existe
# (Esto es opcional y depende de si estás desarrollando un paquete propio)

COPY . .
CMD ["uvicorn", "app.main:app", "--host=0.0.0.0", "--port=8000"]
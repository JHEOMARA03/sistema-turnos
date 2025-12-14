FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY . .

# Comando por defecto: Daphne (servidor ASGI)
CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "core.asgi:application"]

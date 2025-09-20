# Usar Python 3.11 como base
FROM python:3.11-slim

# Instalar dependências do sistema para python-magic e PyPDF2
RUN apt-get update && apt-get install -y \
    libmagic1 \
    && rm -rf /var/lib/apt/lists/*

# Definir diretório de trabalho
WORKDIR /app

# Copiar requirements e instalar dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código da aplicação
COPY app/ ./app/

# Criar diretórios para dados persistentes
RUN mkdir -p /data/uploads /data/database

# Expor porta da aplicação
EXPOSE 5000

# Usar Gunicorn para produção
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "120", "app:app"]

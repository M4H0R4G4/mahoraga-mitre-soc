# Imagem base leve
FROM python:3.11-slim

# Diretório da aplicação
WORKDIR /app

# Copia requirements primeiro (melhor cache)
COPY requirements.txt .

# Instala dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o projeto
COPY . .

# Porta usada pelo Render
EXPOSE 10000

# Comando de produção
CMD ["gunicorn", "-b", "0.0.0.0:10000", "app:app"]

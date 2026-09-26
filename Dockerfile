FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todos os arquivos para o container
# Lembre-se: O Dokploy vai copiar o seu token.pickle junto (ele não pode estar no .gitignore do Dokploy/Git)
COPY . .

# Comando para manter o script rodando em loop contínuo
# O -u garante que os prints() apareçam em tempo real no painel de Logs do Dokploy
CMD ["python", "-u", "atualizar_titulo.py"]

# Folosim o imagine oficială Python ușoară
FROM python:3.9-slim

# Setăm directorul de lucru în container
WORKDIR /app

# Copiem fișierul cu dependințe
COPY requirements.txt .

# Instalăm dependințele
RUN pip install --no-cache-dir -r requirements.txt

# Copiem restul codului (edge_node.py) în container
COPY edge_zone/edge_node.py .

# Expunem portul pe care rulează FastAPI
EXPOSE 8000

# Comanda pentru a porni serverul la lansarea containerului
CMD ["uvicorn", "edge_node:app", "--host", "0.0.0.0", "--port", "8000"]
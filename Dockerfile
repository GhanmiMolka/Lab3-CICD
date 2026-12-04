
# Utiliser une image Python officielle
FROM python:3.11-slim

# Définir le dossier de travail
WORKDIR /app

# Copier le fichier des dépendances
COPY requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY app.py .

# Exposer le port 5000
EXPOSE 10000

# Lancer l'application Flask
CMD ["python", "app.py"]

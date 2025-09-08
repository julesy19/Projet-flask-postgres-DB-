# Étape 1 : Image Python de base
FROM python:3.11-slim

# Étape 2 : Installer les dépendances
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Étape 3 : Copier le code
COPY . .

# Étape 4 : Exposer le port et définir la commande de lancement
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]

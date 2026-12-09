
import os
from flask import Flask

# Création de l'application Flask
app = Flask(__name__)

# Route principale
@app.route("/")
def home():
    return "Bienvenue dans mon Lab 3 - Pipeline CI/CD Docker ok !"

# Lancement de l'application sur le port fourni par Render
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

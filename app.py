
from flask import Flask

# Création de l'application Flask
app = Flask(__name__)

# Route principale
@app.route("/")
def home():
    return "Bienvenue dans mon Lab 3 - Pipeline CI/CD Docker !"

# Lancement de l'application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

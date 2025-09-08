import os
from flask import Flask, render_template
import psycopg2

app = Flask(__name__)

# Connexion à la DB via une variable d'environnement
#DATABASE_URL = os.environ.get("postgresql+psycopg2://postgres:2211@localhost:5432/dvdrental")

def get_connection():
    return psycopg2.connect( dbname="dvdrental",
        user="postgres",
        password="2211",
        host="localhost",
        port="5432")

@app.route("/")
def home():
    # Exemple : récupérer quelques films de dvdrental
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(" SELECT title , description FROM  film limit 8;")
    films = cur.fetchall()
    cur.close()
    conn.close()

    return render_template("index.html", films=films)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

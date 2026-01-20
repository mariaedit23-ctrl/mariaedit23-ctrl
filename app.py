from flask import Flask, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_NAME = "ideavault.db"

def get_db():
    return sqlite3.connect(DB_NAME)

def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS idea_vault (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            idea_title TEXT NOT NULL,
            idea_description TEXT NOT NULL,
            mood TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    db.commit()
    db.close()

@app.route("/", methods=["GET", "POST"])
def index():
    db = get_db()
    if request.method == "POST":
        db.execute(
            "INSERT INTO idea_vault (idea_title, idea_description, mood, created_at) VALUES (?, ?, ?, ?)",
            (
                request.form["title"],
                request.form["description"],
                request.form["mood"],
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )
        )
        db.commit()
        return redirect("/")

    ideas = db.execute("SELECT * FROM idea_vault ORDER BY id DESC").fetchall()
    db.close()

    html = """
    <h2>IdeaVault</h2>
    <form method="POST">
        Judul Ide:<br><input name="title"><br>
        Deskripsi:<br><textarea name="description"></textarea><br>
        Mood:<br><input name="mood"><br><br>
        <button type="submit">Simpan</button>
    </form>
    <hr>
    """
    for i in ideas:
        html += f"<p><b>{i[1]}</b> ({i[3]})<br>{i[2]}<br><small>{i[4]}</small></p>"
    return html

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)

from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import random
import string
import os

app = Flask(__name__)
app.secret_key = "vault-secret-key"

DB_PATH = "data/vault.db"


class EncryptedDatabase:

    def __init__(self, db_name=DB_PATH):

        os.makedirs("data", exist_ok=True)

        self.conn = sqlite3.connect(
            db_name,
            check_same_thread=False
        )

        self.cursor = self.conn.cursor()

        self.create_table()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS credentials(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service TEXT NOT NULL,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        )
        """)

        self.conn.commit()

    def _transform(self, text, key=7):

        return "".join(
            chr((ord(c) + key) % 1114112)
            for c in text
        )

    def _untransform(self, text, key=7):

        return "".join(
            chr((ord(c) - key) % 1114112)
            for c in text
        )

    def save_credentials(self, service, username, password):

        self.cursor.execute(
            """
            INSERT INTO credentials(
                service,
                username,
                password
            )
            VALUES(?,?,?)
            """,
            (
                service.lower(),
                self._transform(username),
                self._transform(password)
            )
        )

        self.conn.commit()

    def fetch_all(self):

        self.cursor.execute("""
        SELECT id,
               service,
               username,
               password
        FROM credentials
        """)

        rows = self.cursor.fetchall()

        result = []

        for row in rows:

            result.append(
                (
                    row[0],
                    row[1].capitalize(),
                    self._untransform(row[2]),
                    self._untransform(row[3])
                )
            )

        return result

    def delete(self, record_id):

        self.cursor.execute(
            "DELETE FROM credentials WHERE id=?",
            (record_id,)
        )

        self.conn.commit()


db = EncryptedDatabase()


@app.route("/")
def home():

    records = db.fetch_all()

    return render_template(
        "index.html",
        records=records
    )


@app.route("/add", methods=["POST"])
def add():

    service = request.form["service"]
    username = request.form["username"]
    password = request.form["password"]

    if not service or not username or not password:

        flash("All fields are required")

        return redirect("/")

    db.save_credentials(
        service,
        username,
        password
    )

    flash("Record saved")

    return redirect("/")


@app.route("/generate")
def generate():

    chars = (
        string.ascii_letters
        + string.digits
        + "!@#$%^&*"
    )

    password = "".join(
        random.choice(chars)
        for _ in range(14)
    )

    return password


@app.route("/delete/<int:id>")
def delete(id):

    db.delete(id)

    flash("Record deleted")

    return redirect("/")


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
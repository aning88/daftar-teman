from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Konfigurasi koneksi MariaDB/MySQL
db_config = {
    "host": "10.109.102.11",      # ganti sesuai server DB kamu
    "user": "root",           # username MariaDB/MySQL
    "password": "pc-lab-2",   # password user DB
    "database": "friends_db"  # nama database
}

# Fungsi koneksi
def get_db_connection():
    return mysql.connector.connect(**db_config)

# Inisialisasi tabel jika belum ada
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS friends (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INT NOT NULL
        )
    ''')
    conn.commit()
    cursor.close()
    conn.close()

@app.route("/")
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM friends")
    friends = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", friends=friends)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO friends (name, age) VALUES (%s, %s)", (name, age))
        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("index"))

    return render_template("add.html")

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", debug=True)

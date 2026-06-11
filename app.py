from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("buspass.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS buspass(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        source TEXT,
        destination TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/apply', methods=['POST'])
def apply():

    name = request.form['name']
    age = request.form['age']
    source = request.form['source']
    destination = request.form['destination']

    conn = sqlite3.connect("buspass.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO buspass(name,age,source,destination) VALUES(?,?,?,?)",
        (name, age, source, destination)
    )

    conn.commit()
    conn.close()

    return redirect('/view')

@app.route('/view')
def view():

    conn = sqlite3.connect("buspass.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM buspass")
    data = cursor.fetchall()

    conn.close()

    return render_template("view.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)

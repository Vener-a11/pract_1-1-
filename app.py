from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('books.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER,
        genre TEXT,
        copies INTEGER
    )''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = get_db_connection()
    books = conn.execute('SELECT * FROM books').fetchall()
    conn.close()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        conn = get_db_connection()
        conn.execute('INSERT INTO books (title, author, year, genre, copies) VALUES (?, ?, ?, ?, ?)',
                    (request.form['title'], request.form['author'],
                     request.form['year'], request.form['genre'],
                     request.form['copies']))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add_book.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

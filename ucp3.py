import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "perpus.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS peminjaman (
                 idBuku INTEGER PRIMARY KEY AUTOINCREMENT,
                 namaPeminjam VARCHAR(50) NOT NULL,
                 namaBuku VARCHAR(50) NOT NULL,
                 tanggalPeminjaman INT,
                 tanggalPengembalian INT
                )
    ''')
    conn.commit()
    conn.commit()

@app.route('/')
def index():
    conn = connectdb()
    peminjaman = conn.execute("SELECT * FROM peminjaman").fetchall()
    conn.close()
    return render_template('index.html', peminjaman=peminjaman)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        namaPeminjam = request.form['namaPeminjam']
        namaBuku = request.form['namaBuku']
        tanggalPeminjaman = request.form['tanggalPeminjaman']
        tanggalPengembalian = request.form['tanggalPengembalian']
        conn = connectdb()
        conn.execute("INSERT INTO peminjaman (namaPeminjam, namaBuku, tanggalPeminjaman, tanggalPengembalian)VALUES (?,?,?,?)", namaPeminjam, namaBuku, tanggalPeminjaman, tanggalPengembalian)
        conn.commit()
        conn.close()
        return redirect(url_for(index))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    peminjam = conn.execute('SELECT * FROM peminjaman WHERE id = ?', (id,)).fetchone()
    if not peminjam:
        return "Data peminjam tidak ditemukan", 404
    
    if request.method == 'POST':
        namaPeminjam = request.form['namaPeminjam']
        namaBuku = request.form['namaBuku']
        tanggalPeminjaman = request.form['tanggalPeminjaman']
        tanggalPengembalian = request.form['tanggalPengembalian']
        conn = connectdb()
        conn.execute("INSERT INTO peminjaman (namaPeminjam, namaBuku, tanggalPeminjaman, tanggalPengembalian)VALUES (?,?,?,?)", namaPeminjam, namaBuku, tanggalPeminjaman, tanggalPengembalian)
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', peminjam=peminjam)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute('DELETE FROM peminjam WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
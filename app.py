from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__, static_url_path='/static', static_folder='static')

# Fungsi untuk membuat atau menghubungkan ke database
def init_db():
    conn = sqlite3.connect('perpus.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS peminjaman 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  nama_peminjam TEXT, nama_buku TEXT, 
                  tanggal_peminjaman TEXT, tanggal_pengembalian TEXT)''')
    conn.commit()
    conn.close()

# Inisialisasi database saat aplikasi dijalankan
init_db()

# Halaman utama untuk menampilkan data peminjaman
@app.route('/')
def index():
    conn = sqlite3.connect('perpus.db')
    c = conn.cursor()
    c.execute("SELECT * FROM peminjaman")
    data = c.fetchall()
    conn.close()
    return render_template('index.html', peminjaman=data)

# Halaman untuk menambah data peminjaman
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nama_peminjam = request.form['nama_peminjam']
        nama_buku = request.form['nama_buku']
        tanggal_peminjaman = request.form['tanggal_peminjaman']
        tanggal_pengembalian = request.form['tanggal_pengembalian']
        
        conn = sqlite3.connect('perpus.db')
        c = conn.cursor()
        c.execute("INSERT INTO peminjaman (nama_peminjam, nama_buku, tanggal_peminjaman, tanggal_pengembalian) VALUES (?, ?, ?, ?)",
                  (nama_peminjam, nama_buku, tanggal_peminjaman, tanggal_pengembalian))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

# Halaman untuk mengedit data peminjaman
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = sqlite3.connect('perpus.db')
    c = conn.cursor()
    if request.method == 'POST':
        nama_peminjam = request.form['nama_peminjam']
        nama_buku = request.form['nama_buku']
        tanggal_peminjaman = request.form['tanggal_peminjaman']
        tanggal_pengembalian = request.form['tanggal_pengembalian']
        c.execute("UPDATE peminjaman SET nama_peminjam=?, nama_buku=?, tanggal_peminjaman=?, tanggal_pengembalian=? WHERE id=?",
                  (nama_peminjam, nama_buku, tanggal_peminjaman, tanggal_pengembalian, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    c.execute("SELECT * FROM peminjaman WHERE id=?", (id,))
    data = c.fetchone()
    conn.close()
    return render_template('edit.html', peminjaman=data)

# Halaman untuk menghapus data peminjaman
@app.route('/hapus/<int:id>')
def hapus(id):
    conn = sqlite3.connect('perpus.db')
    c = conn.cursor()
    c.execute("DELETE FROM peminjaman WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
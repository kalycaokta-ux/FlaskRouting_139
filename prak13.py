from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/hasil', methods=['POST'])
def hasil():
    nama = request.form['nama']
    nim = request.form['nim']
    kelas = request.form['kelas']

    return render_template(
        'hasil.html',
        nama=nama,
        nim=nim,
        kelas=kelas
    )

if __name__ == '__main__':
    app.run(debug=True)

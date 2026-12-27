
from flask import Flask, render_template, request

app = Flask(__name__)


# Fungsi Caesar Cipher
def caesar_cipher(teks, key):
    hasil = ""

    for huruf in teks:
        if huruf.isupper():
            kode = (ord(huruf) - 65 + key) % 26
            hasil += chr(kode + 65)

        elif huruf.islower():
            kode = (ord(huruf) - 97 + key) % 26
            hasil += chr(kode + 97)

        else:
            hasil += huruf

    return hasil


# Halaman utama
@app.route("/", methods=["GET", "POST"])
def index():
    hasil = ""
    pesan = ""
    key = 3
    metode = "enkripsi"

    if request.method == "POST":
        pesan = request.form.get("pesan", "")
        metode = request.form.get("metode", "enkripsi")

        try:
            key = int(request.form.get("key", 3))

            if metode == "enkripsi":
                hasil = caesar_cipher(pesan, key)

            elif metode == "dekripsi":
                hasil = caesar_cipher(pesan, -key)

        except ValueError:
            hasil = "Kunci harus berupa angka!"

    return render_template(
        "index.html",
        hasil=hasil,
        pesan=pesan,
        key=key,
        metode=metode
    )



if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )


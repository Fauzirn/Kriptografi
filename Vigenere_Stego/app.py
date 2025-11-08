# app.py
from flask import Flask, render_template, request, send_from_directory
import os
from vigenere import vigenere_encrypt, vigenere_decrypt
from steganography import hide_text_in_image, extract_text_from_image

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt():
    text = request.form['message']
    key = request.form['key']
    file = request.files['image']
    if not text or not key or not file:
        return "Lengkapi semua input", 400

    image_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(image_path)

    cipher = vigenere_encrypt(text, key)
    output_name = "stego_" + file.filename
    output_path = os.path.join(UPLOAD_FOLDER, output_name)

    hide_text_in_image(image_path, output_path, cipher)
    return render_template('index.html', stego_image=output_name, success="Pesan berhasil disembunyikan!")

@app.route('/decrypt', methods=['POST'])
def decrypt():
    key = request.form['key']
    file = request.files['image']
    if not key or not file:
        return "Lengkapi semua input", 400

    stego_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(stego_path)

    try:
        hidden_cipher = extract_text_from_image(stego_path)
        plaintext = vigenere_decrypt(hidden_cipher, key)
        return render_template('index.html', decrypted_text=plaintext)
    except Exception as e:
        return f"Gagal mengekstrak: {e}", 500

@app.route('/static/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request, send_file
import os
from crypto_utils.aes_utils import *
from crypto_utils.hmac_utils import *
from crypto_utils.file_handler import *
from crypto_utils.ai_analysis import *

app = Flask(__name__)

create_folders()


latest_hmac = ""

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt():

    global latest_hmac

    uploaded_file = request.files['file']

    if uploaded_file.filename == '':
        return "No file selected"

    input_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
    uploaded_file.save(input_path)

    encrypted_path = os.path.join(
        ENCRYPTED_FOLDER,
        uploaded_file.filename + '.enc'
    )
    password = request.form['password']

    AES_KEY, HMAC_KEY = derive_keys(password)
    encrypt_file(input_path, encrypted_path, AES_KEY)

    latest_hmac = generate_hmac(encrypted_path, HMAC_KEY)
    entropy = calculate_entropy(encrypted_path)

    ai_report = generate_ai_analysis(entropy)

    return render_template(
        'index.html',
        encrypted_file=encrypted_path,
        hmac_value=latest_hmac,
        entropy=entropy,
        ai_report=ai_report
    )


@app.route('/decrypt', methods=['POST'])
def decrypt():

    uploaded_file = request.files['encrypted_file']
    received_hmac = request.form['hmac']

    encrypted_path = os.path.join(
        ENCRYPTED_FOLDER,
        uploaded_file.filename
    )

    uploaded_file.save(encrypted_path)
    password = request.form['password']

    AES_KEY, HMAC_KEY = derive_keys(password)
    verified = verify_hmac(
        encrypted_path,
        HMAC_KEY,
        received_hmac
    )

    if not verified:
        return render_template(
            'index.html',
            tampered=True
        )

    decrypted_path = os.path.join(
        DECRYPTED_FOLDER,
        'decrypted_' + uploaded_file.filename.replace('.enc', '')
    )

    decrypt_file(
        encrypted_path,
        decrypted_path,
        AES_KEY
    )

    return render_template(
        'index.html',
        decryption_success=True,
        decrypted_file=decrypted_path
    )

@app.route('/download/<path:filename>')
def download(filename):
    return send_file(filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
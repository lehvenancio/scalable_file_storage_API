from flask import Flask, request, jsonify, send_file, render_template
import os
from database import db


# importar sua lógica
import logic.storage as storage

app = Flask(__name__)

db.create_table

@app.route('/')
def home():
    return render_template('index.html')

# =========================
# 📤 UPLOAD
# =========================

@app.route('/upload', methods=['POST'])
def upload():
    try:
        # 1. verificar se veio arquivo
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400

        file = request.files['file']

        # 2. verificar nome
        if file.filename == '':
            return jsonify({"error": "Empty filename"}), 400

        # 3. chamar lógica
        result = storage.upload_file(file)

        # 4. retornar resposta
        return jsonify({
            "message": "Upload successful",
            "data": result
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================
# 📥 DOWNLOAD
# =========================
@app.route('/download/<file_id>', methods=['GET'])
def download(file_id):
    try:
        # 1. chamar lógica
        file_path = storage.get_file(file_id)

        # 2. verificar se arquivo existe
        if not file_path or not os.path.exists(file_path):
            return jsonify({"error": "File not found"}), 404

        # 3. enviar arquivo
        return send_file(file_path, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================
# 📄 LISTAR ARQUIVOS (opcional)
# =========================
@app.route('/files', methods=['GET'])
def list_files():
    try:
        files = storage.list_files()

        return jsonify({
            "files": files
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================
# 🚀 INICIAR SERVIDOR
# =========================
if __name__ == '__main__':
    app.run(debug=True)
import os
import uuid
from datetime import datetime

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def save_file(file):
    # nome original
    original_name = file.filename

    # pegar extensão (.png, .pdf...)
    file_type = os.path.splitext(original_name)[1].lower()

    # =========================
    # ✅ VALIDAÇÃO DE TIPO
    # =========================
    ALLOWED_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.pdf'}

    if not file_type:
        raise Exception("File has no extension")

    if file_type not in ALLOWED_EXTENSIONS:
        raise Exception(f"File type '{file_type}' is not allowed")

    # gerar nome único
    internal_name = f"{uuid.uuid4()}{file_type}"

    # caminho completo
    full_path = os.path.join(UPLOAD_FOLDER, internal_name)

    # salvar arquivo
    file.save(full_path)

    # tamanho do arquivo
    file_size = os.path.getsize(full_path)

    # data de upload
    upload_date = datetime.now().strftime('%d/%m/%y %H:%M')

    return (
        original_name,
        internal_name,
        full_path,
        upload_date,
        file_size,
        file_type
    )

# =========================
# 🔍 VERIFICAR SE EXISTE
# =========================
def file_exists(path_to_file):
    return os.path.exists(path_to_file)
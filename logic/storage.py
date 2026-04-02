from logic import file_manager
from database import db


# =========================
# 📤 UPLOAD
# =========================
def upload_file(file):
    # 1. salvar arquivo no disco
    file_infos = file_manager.save_file(file)

    # 2. salvar metadados no banco
    db.insert_data_sql(file_infos)

    # 3. retornar dados para API
    return {
        "original_name": file_infos[0],
        "internal_name": file_infos[1],
        "path": file_infos[2],
        "upload_date": file_infos[3],
        "size": file_infos[4],
        "type": file_infos[5]
    }


# =========================
# 📥 DOWNLOAD
# =========================
def get_file(file_id):
    # 1. buscar caminho no banco
    path = db.get_path(file_id)

    if not path:
        return None

    # 2. verificar se arquivo existe no disco
    if not file_manager.file_exists(path):
        return None

    # 3. retornar caminho (para o send_file do Flask)
    return path


# =========================
# 📄 LISTAR ARQUIVOS
# =========================
def list_files():
    files = db.all_files()

    # transformar em formato JSON-friendly
    return [
        {
            "id": f[0],
            "name": f[1],
            "upload_date": f[2]
        }
        for f in files
    ]
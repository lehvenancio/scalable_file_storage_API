import sqlite3

DB_NAME = 'mydatabase.db'


# =========================
# 🔌 CONEXÃO
# =========================
def connect():
    return sqlite3.connect(DB_NAME)


# =========================
# 🏗️ CRIAR TABELA
# =========================
def create_table():
    conn = connect()
    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS files (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        ORIGINAL_NAME TEXT,
        INTERNAL_NAME TEXT,
        FILE_PATH TEXT,
        UPLOAD_DATE TEXT,
        FILE_SIZE INTEGER,
        FILE_TYPE TEXT
    )
    """

    cursor.execute(query)
    conn.commit()
    conn.close()


# =========================
# 📥 INSERIR DADOS
# =========================
def insert_data_sql(file_infos):
    conn = connect()
    cursor = conn.cursor()

    query = """
    INSERT INTO files 
    (ORIGINAL_NAME, INTERNAL_NAME, FILE_PATH, UPLOAD_DATE, FILE_SIZE, FILE_TYPE) 
    VALUES (?, ?, ?, ?, ?, ?)
    """

    cursor.execute(query, file_infos)

    conn.commit()
    conn.close()


# =========================
# 🔍 BUSCAR CAMINHO (DOWNLOAD)
# =========================
def get_path(file_id):
    conn = connect()
    cursor = conn.cursor()

    query = "SELECT FILE_PATH FROM files WHERE ID = ?"
    cursor.execute(query, (file_id,))

    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0]  # retorna o caminho
    return None


# =========================
# 📄 LISTAR ARQUIVOS
# =========================
def all_files():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT ID, ORIGINAL_NAME, UPLOAD_DATE FROM files")

    files = cursor.fetchall()
    conn.close()

    return files
# 📁 Scalable File Storage API

A backend file management system built with Flask that allows users to upload, store, list, and download files using unique identifiers.

---

## 🚀 Features

- 📤 Upload files with unique internal naming (UUID)
- 📥 Download files by ID
- 📄 List uploaded files
- 🗄 Store file metadata in database
- 🧠 Clean architecture (API, logic, storage, database separation)

---

## 🛠 Tech Stack

- Python
- Flask
- SQLite
- HTML/CSS

---

## 📂 Project Structure
file-upload-system/

│├── app.py # Flask API (routes)

├── requirements.txt

├── README.md

│├── logic/

│├── storage.py # Business logic

│ └── file_manager.py # File handling

│├── database/

│ └── db.py # Database layer

│├── templates/

│ └── index.html # Frontend

│└── uploads/ # Ignored (user files)


---

## ▶️ How to Run

```bash
git clone https://github.com/YOUR-USERNAME/file-upload-system
cd file-upload-system

pip install -r requirements.txt
python app.py
```
Open in browser:

```bash
http://127.0.0.1:5000
```

Download file

```bash
GET /download/<file_id>
```

List files
```bash
GET /files
```
---

## 🧠 Architecture

This project follows a layered architecture:

app.py → handles HTTP requests (Flask routes)

storage.py → business logic

file_manager.py → file operations

db.py → database interaction

---

## ⚠️ Limitations

* No authentication system

* Local file storage only

* No file type validation (can be improved)

---

## 🚀 Future Improvements

* Add authentication (JWT)

* Integrate cloud storage (AWS S3 / Google Cloud)

* Add file validation and size limits

* Deploy to cloud (Render / Railway)

---

## 👨‍💻 Author

Leandro Venancio
Software Engineering Student
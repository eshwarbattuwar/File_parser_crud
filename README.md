# File_parser_crud

A FastAPI-based project that provides CRUD operations with file parsing functionality.  
This project allows you to upload files (CSV/JSON), parse their data, and perform CRUD operations on the parsed records.

---

## 🚀 Features
- CRUD operations on parsed data
- File upload and parsing
- RESTful API with JSON responses
- Postman collection provided for easy testing

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/File_parser_crud.git
cd File_parser_crud
```

### 2. Create virtual environment and activate
```bash
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize the database
```bash
python init_db.py
```

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

The server will start at: `http://127.0.0.1:8000/`

API documentation available at:  
- Swagger UI → `http://127.0.0.1:8000/docs`  
- ReDoc → `http://127.0.0.1:8000/redoc`

---

## 📌 API Endpoints

### 1. Upload & Parse File
**POST** `/files/upload/`  
Upload a CSV/JSON file to be parsed and stored.

**Sample Request (Postman):**
```
POST /files/upload/
Content-Type: multipart/form-data
Body:
  file: sample.csv
```

**Sample Response:**
```json
{
  "message": "File uploaded and parsed successfully",
  "data": [
    {"id": 1, "name": "Alice", "score": 85},
    {"id": 2, "name": "Bob", "score": 90}
  ]
}
```

---

### 2. List Parsed Records
**GET** `/records/`

**Response:**
```json
[
  {"id": 1, "name": "Alice", "score": 85},
  {"id": 2, "name": "Bob", "score": 90}
]
```

---

### 3. Retrieve Record by ID
**GET** `/records/{id}`

**Response:**
```json
{"id": 1, "name": "Alice", "score": 85}
```

---

### 4. Update Record
**PUT** `/records/{id}`

**Sample Request:**
```json
{"name": "Alice Smith", "score": 95}
```

**Response:**
```json
{"id": 1, "name": "Alice Smith", "score": 95}
```

---

### 5. Delete Record
**DELETE** `/records/{id}`

**Response:**
```json
{"message": "Record deleted successfully"}
```

---

## 🧪 Testing with Postman
- Import the provided Postman collection file `File_parser_crud.postman_collection.json`
- Test all endpoints directly

---

## 📂 Project Structure
```
File_parser_crud/
├── app/
│   ├── __init__.py
│   ├── crud.py           # CRUD operations
│   ├── database.py       # Database connection
│   ├── main.py           # FastAPI entry point
│   ├── models.py         # SQLAlchemy models
│   ├── schemas.py        # Pydantic schemas
│   ├── utils.py          # File parsing helpers
│   └── routes/           # API routes
│
├── migrations/           # Alembic migrations
├── uploads/              # Uploaded files
├── init_db.py            # DB initialization script
├── requirements.txt
└── README.md
```

---

## 📖 Sample Data File
You can upload CSV/JSON files with structured data such as:
```csv
id,name,score
1,Alice,85
2,Bob,90
```

---

## ✅ Assignment Checklist
- [x] CRUD operations
- [x] File parsing
- [x] REST API
- [x] Sample requests/responses
- [x] Postman collection
- [x] README with setup instructions

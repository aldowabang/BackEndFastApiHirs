# HRIS API (Human Resource Information System)

## 📋 Deskripsi Project
HRIS API adalah aplikasi backend modern yang dibangun menggunakan **FastAPI** untuk mengelola data sumber daya manusia (SDM) perusahaan. Sistem ini dirancang dengan arsitektur RESTful API yang modular, aman, dan mudah dikembangkan.

Project ini menangani manajemen data karyawan, struktur organisasi (departemen & jabatan), serta otentikasi pengguna sistem. Menggunakan **PostgreSQL** sebagai database utama dan **SQLAlchemy** sebagai ORM.

## 🛠 Teknologi yang Digunakan
- **Language**: Python 3.10+
- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Data Validation**: Pydantic
- **Server**: Uvicorn

## 📂 Struktur Modul
Aplikasi menggunakan struktur folder yang rapi untuk skalabilitas:
- `app/api/v1` - Endpoint API (Router)
- `app/models` - Definisi Tabel Database (User, Employee, Position, Department)
- `app/schemas` - Validasi Data Input/Output (Request/Response)
- `app/crud.py` - Logika Bisnis & Operasi Database
- `app/core` - Konfigurasi Global & Environment Variables

## ✨ Fitur Utama
1. **Manajemen User**
   - CRUD User
   - Role-based access (dasar)
2. **Manajemen Karyawan (Employee)**
   - Data kepegawaian (Gaji, Tanggal Masuk, Status)
   - Relasi 1-to-1 dengan User
3. **Struktur Organisasi**
   - Manajemen Departemen
   - Manajemen Posisi/Jabatan
4. **Registrasi Terintegrasi**
   - Transaksi atomik untuk pendaftaran Karyawan baru (User + Employee dibuat bersamaan)

## 🚀 Cara Instalasi & Menjalankan

### 1. Clone & Setup Environment
```bash
# Clone repository
git clone <repository_url>
cd fastApiV2

# Buat virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate     # Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Konfigurasi Database
Salin file `.env.example` ke `.env` dan sesuaikan dengan kredensial database Anda:
```bash
cp .env.example .env
```
Edit `.env`:
```ini
DATABASE_URL=postgresql://user:password@localhost:5432/hris_db
```

### 4. Jalankan Aplikasi
```bash
uvicorn app.main:app --reload
```
Server akan berjalan di `http://localhost:8000`.

## 📚 Dokumentasi API
Dokumentasi interaktif (Swagger UI) tersedia secara otomatis di:
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)


<!-- fastApiV2/
├── .env                    # Variabel environment (rahasia)
├── .env.example            # Contoh variabel environment
├── .gitignore              # Daftar file yang diabaikan git
├── requirements.txt        # Daftar dependensi Python
├── README.md               # Dokumentasi proyek
├── app/
│   ├── main.py             # Entry point aplikasi
│   ├── database.py         # Konfigurasi koneksi database
│   ├── crud.py             # Operasi CRUD (Create, Read, Update, Delete)
│   ├── core/
│   │   └── config.py       # Konfigurasi global aplikasi
│   ├── models/             # Model database (struktur tabel)
│   │   ├── user.py
│   │   ├── employee.py
│   │   ├── department.py
│   │   └── position.py
│   ├── schemas/            # Schema validasi request/response
│   │   ├── user.py
│   │   ├── employee.py
│   │   ├── department.py
│   │   ├── position.py
│   │   └── registration.py
│   └── api/v1/
│       ├── __init__.py     # Router utama API v1
│       └── endpoints/       # Endpoint API
│           ├── users.py
│           ├── employees.py
│           ├── departments.py
│           ├── positions.py
│           └── registration.py
└── tests/                  # Unit test -->
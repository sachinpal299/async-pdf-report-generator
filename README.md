# 📄 Async PDF Report Generator

A Django REST Framework project that generates PDF reports asynchronously using Celery and Redis. The generated report is stored in the media folder and automatically sent to the user's email.

---

## 🚀 Features

- JWT Authentication
- Async Background Tasks using Celery
- Redis as Message Broker
- PDF Generation using ReportLab
- Email PDF Attachment
- Report Status Tracking
- SQLite Database
- REST APIs
- Service Layer Architecture

---

## 🛠 Tech Stack

- Python
- Django
- Django REST Framework
- Celery
- Redis
- SQLite
- ReportLab
- Simple JWT

---

## 📂 Project Structure

```
pdf_project/
│
├── accounts/
├── reports/
├── config/
├── media/
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/pdf-report-generator.git
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

### Install Packages

```bash
pip install -r requirements.txt
```

### Create .env File

Copy

```
.env.example
```

to

```
.env
```

Fill all required values.

---

## Run Redis

```bash
redis-server
```

---

## Run Celery

```bash
celery -A config worker -P solo -l info
```

---

## Run Django

```bash
python manage.py runserver
```

---

## API Endpoints

### Login

```
POST /accounts/login/
```

### Create Report

```
POST /reports/create/
```

### Report List

```
GET /reports/
```

### Report Detail

```
GET /reports/<id>/
```

---

## Project Flow

```
User
   │
   ▼
Create Report API
   │
   ▼
Celery Task
   │
   ▼
Generate PDF
   │
   ▼
Save PDF
   │
   ▼
Send Email
   │
   ▼
Update Report Status
```

---

## Author

Sachin Pal
# 📝 Full Stack Todo App

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.101.0-green)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28-orange)](https://streamlit.io/)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A **full-stack Todo application** built with **FastAPI** (backend) and **Streamlit** (frontend).  
Manage your tasks efficiently with a clean UI and a fast backend API.

---

## 🚀 Features

- Create, read, update, and delete tasks (CRUD)
- Mark tasks as completed
- Interactive and user-friendly UI using Streamlit
- RESTful API with FastAPI
- Modular and maintainable code structure
- Easy setup for local development

---

## 🛠 Tech Stack

| Layer      | Technology           |
|-----------|--------------------|
| Backend   | Python, FastAPI, Pydantic, SQLAlchemy |
| Frontend  | Python, Streamlit   |
| Database  | SQLite (or custom DB) |
| Version Control | Git, GitHub |

---

## 📁 Project Structure
Full_Stack-todo_app/
│
├── backend/
│ ├── main.py # FastAPI app entrypoint
│ ├── models.py # Database models
│ ├── schemas.py # Pydantic schemas
│ └── database.py # Database connection
│
├── frontend/
│ ├── app.py # Streamlit app
│ ├── style.css # Frontend styling
│ └── .streamlit/config.toml # Streamlit configuration
│
├── .gitignore # Ignore venv, pycache, etc.
├── requirements.txt # Backend dependencies
├── frontend/requirements.txt # Frontend dependencies
└── README.md # Project documentation


---

## 💻 Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/Full_Stack-todo_app.git
cd Full_Stack-todo_app

2️⃣ Setup Backend
cd backend
python -m venv venv
# Activate virtual environment
venv\Scripts\activate       # Windows
# OR
source venv/bin/activate    # Linux/Mac
pip install -r requirements.txt

3️⃣ Setup Frontend
cd ../frontend
python -m venv venv
# Activate virtual environment
venv\Scripts\activate       # Windows
# OR
source venv/bin/activate    # Linux/Mac
pip install -r requirements.txt

▶️ Usage
Start Backend
cd backend
venv\Scripts\activate       # Windows
uvicorn main:app --reload


Backend runs on http://127.0.0.1:8000

Start Frontend
cd frontend
venv\Scripts\activate       # Windows
streamlit run app.py


Open http://localhost:8501 in your browser to view the app.

# ⚡ FastAPI Password Generator

A modern API built with **FastAPI** and **uv**. Developed as a learning project to explore asynchronous web frameworks and efficient Python package management.

## ✨ Features
* **Educational Focus:** Built to demonstrate FastAPI and `uv` integration.
* **High Security:** Uses a mix of uppercase/lowercase letters, digits, and special characters.
* **Customizable:** Easily adjust the password length via API parameters.

## 🚀 Installation & Setup

1. **Clone the repository:**
```bash
git clone [https://github.com/dimpanas/password_generator.git](https://github.com/dimpanas/password_generator.git)
cd password_generator
```

2. **Sync dependencies and create virtual environment:**
```bash
uv sync
```

3. **Run the server:**
```bash
uv run uvicorn main:app --reload
```

## 🛠️ Tech Stack
* **Framework:** [FastAPI](https://fastapi.tiangolo.com/)
* **Package Manager:** [uv](https://docs.astral.sh/uv/)
* **Server:** [Uvicorn](https://www.uvicorn.org/)

## 📖 API Documentation
Once the server is running, you can access the interactive API docs at:

* **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

# FastAPI Task Management System

A lightweight, efficient Task Management API built with **FastAPI** and **SQLite3**. This project demonstrates core CRUD operations using professional Python patterns like context managers and generators.

## 🚀 Features

- **Create**: Add tasks with unique IDs generated via timestamps.
- **Read**: Fetch all tasks efficiently using Python Generators.
- **Update**: Modify existing task names by ID.
- **Delete**: Remove tasks from the database.
- **Count**: Get total task count using optimized SQL queries.

## 🛠️ Technology Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: SQLite3
- **Data Validation**: Pydantic
- **Language**: Python 3.x

## 📁 Project Structure

- `main.py`: Entry point for the FastAPI application and routes.
- `task_service/task.py`: Contains the `TaskService` logic (SQL execution).
- `database.py`: Handles initial database and table creation.

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/GhulamQadir/fastapi-sqlite-backend.git
   cd fastapi-sqlite-backend
   ```
2. **Create a virtual environment:**
   python -m venv venv
   - To activate:
     Windows: venv\Scripts\activate
     Mac/Linux: source venv/bin/activate

3. **Install dependencies:**
   ```
   pip install fastapi uvicorn pydantic
   ```
4. **Run the application:**
   ```bash
   fastapi dev
   ```
   
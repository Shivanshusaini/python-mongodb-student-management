"# python-mongodb-student-management" 
# Python MongoDB Student Management System

A simple command-line Student Management System built with **Python** and **MongoDB**, demonstrating CRUD operations using the PyMongo library.

## Features

- Connect to MongoDB using PyMongo
- Add new students
- View all students
- Update student details
- Delete student records
- Add and manage articles
- Exception handling for duplicate records
- Object-Oriented Programming (OOP) implementation
- Clean and modular code structure

## Technologies Used

- Python 3
- MongoDB
- PyMongo
- OOP (Object-Oriented Programming)

## Project Structure

```text
python-mongodb-student-management/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env (optional)
└── venv/ (ignored)
|__ _pycache__/ (ignored)
```

## Database Structure

### Database

```text
Pythondb
```

### Collections

#### Students Collection (`py_collection`)

```json
{
    "_id": 1,
    "name": "Vishwash",
    "Roll_no": "1001",
    "Branch": "CSE"
}
```

#### Articles Collection (`articles`)

```json
{
    "title": "Python OOP",
    "author": "Shivanshu",
    "views": 100
}
```

## Concepts Covered

This project covers the following MongoDB and Python concepts:

### Python Concepts

- Classes and Objects
- Constructors (`__init__`)
- Methods
- Exception Handling
- Object-Oriented Programming (OOP)
- Clean Code Structure

### MongoDB Concepts

- MongoDB Connection
- Database Creation
- Collection Creation
- Insert One Document
- Find Documents
- Update Documents
- Delete Documents
- Duplicate Key Handling
- Working with Multiple Collections

### PyMongo Operations

- `insert_one()`
- `find()`
- `find_one()`
- `update_one()`
- `delete_one()`
- `delete_many()`

## Installation

Clone the repository:

```bash
git clone https://github.com/Shivanshusaini/python-mongodb-student-management.git
```

Move into the project directory:

```bash
cd python-mongodb-student-management
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

Start MongoDB locally:

```bash
mongod
```

Run the application:

```bash
python app.py
```

## Learning Outcomes

By building this project, I learned:

- Connecting Python applications with MongoDB
- Performing CRUD operations using PyMongo
- Managing multiple collections within a database
- Handling duplicate records and exceptions
- Applying OOP principles in real-world projects
- Writing cleaner and maintainable Python code

## Future Improvements

- Interactive menu-driven interface
- Search student by ID
- Search articles by title
- Logging support
- Unit testing
- MongoDB Atlas integration
- REST API using Flask or Django

## Author

**Shivanshu Saini**

GitHub: https://github.com/Shivanshusaini
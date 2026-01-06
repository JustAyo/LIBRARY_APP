# Django Library Management System

A Django-based library application that allows users to browse books, borrow and return them, and track borrowing history.

## Features
- Book browsing
- Borrow & return logic
- Event-based borrow tracking
- User-specific borrow history
- Django messages for feedback

## Tech Stack
- Python
- Django
- SQLite (dev)

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

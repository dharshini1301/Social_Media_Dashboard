# Social Media Dashboard

A Social Media Dashboard built using FastAPI, HTML, CSS, and SQLite. This project allows users to view and create posts for Facebook and Instagram through a simple web interface.

## Features

* User Login Page
* Facebook Dashboard
* Instagram Dashboard
* Create Facebook Posts
* Create Instagram Posts
* Store Posts in SQLite Database
* Display Posts from Database
* Post Counter
* Simple and Responsive UI using CSS

## Technologies Used

### Frontend

* HTML
* CSS

### Backend

* Python
* FastAPI
* Jinja2 Templates

### Database

* SQLite

### Tools

* PyCharm
* DB Browser for SQLite
* Git & GitHub

## Project Structure

Social_Media_Dashboard/

├── main.py

├── templates/

│ ├── login.html

│ ├── facebook.html

│ └── instagram.html

├── static/

│ └── style.css

├── social_media.db

└── README.md

## How to Run

1. Clone the repository

```bash
git clone https://github.com/dharshini1301/Social_Media_Dashboard.git
```

2. Navigate to the project folder

```bash
cd Social_Media_Dashboard
```

3. Install dependencies

```bash
pip install fastapi uvicorn jinja2 python-multipart
```

4. Run the application

```bash
python -m uvicorn main:app --reload
```

5. Open in browser

```text
http://127.0.0.1:8000
```

## Learning Outcomes

This project helped me learn:

* FastAPI routing
* HTML template rendering with Jinja2
* Form handling using FastAPI
* SQLite database integration
* CRUD basics (Create and Read operations)
* Git and GitHub workflow
* Full-stack web application fundamentals

## Author

Dharshini T

Student Developer | Python | FastAPI | SQLite | Web Development

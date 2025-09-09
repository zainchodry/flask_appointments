# 🏥 Flask Online Appointment Booking System

A simple **Flask web application** that allows **clients** to book appointments with **service providers** (e.g., doctors, tutors).

## 🚀 Features
- User authentication (Register/Login/Logout)
- Two user roles: **Client** and **Provider**
- Providers can add available slots (date & time)
- Clients can book appointments with providers
- Dashboard for both clients and providers
- Flash messages for feedback
- SQLite database

## 🛠 Tech Stack
- **Backend:** Flask, SQLAlchemy, Flask-Login, Flask-WTF, Bcrypt
- **Frontend:** HTML, Jinja2, Bootstrap, CSS
- **Database:** SQLite (default, can be replaced with PostgreSQL/MySQL)

## 📂 Project Structure
```
flask_appointments/
│── app.py
│── config.py
│── requirements.txt
│── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── appointments.html
│   ├── book.html
│── static/
│   └── style.css
```

## ⚙️ Installation
1. Clone this repository or download the source code.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate    # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open in browser: `http://127.0.0.1:5000/`

## 🔑 Default Roles
- **Provider:** Can add availability & view booked appointments.
- **Client:** Can book appointments with providers.

## 📸 Screenshots (add later)
- Register Page
- Login Page
- Dashboard
- Book Appointment

## 🚀 Future Improvements
- Email/SMS reminders
- Cancel/reschedule appointments
- Google Calendar integration
- Admin panel for managing users

---
👨‍💻 Developed for learning Flask with real-world project use cases.
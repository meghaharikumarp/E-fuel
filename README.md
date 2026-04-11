⛽ FuelJet – Online Fuel Ordering System

📌 Overview

FuelJet is a web-based application that allows users to order fuel (petrol/diesel) online and get it delivered to their location. The system provides a simple and efficient way to manage fuel requests, track transactions, and handle delivery operations.

---

🚀 Features

- 👤 User Registration & Login
- ⛽ Order Petrol/Diesel Online
- 📍 Location-Based Fuel Delivery
- 📜 Transaction History
- 🔐 Secure Authentication System
- 🛠 Admin Dashboard for Managing Orders & Users

---

🏗️ Tech Stack

- Backend: Django (Python)
- Frontend: HTML, CSS, JavaScript
- Database: SQLite / PostgreSQL
- Version Control: Git & GitHub

---

⚙️ Installation & Setup

1️⃣ Clone the Repository

git clone https://github.com/meghaharikumarp/E-fuel.git
cd fueljet

2️⃣ Create Virtual Environment

python -m venv venv

3️⃣ Activate Virtual Environment

- Windows:

venv\Scripts\activate

- Linux/Mac:

source venv/bin/activate

4️⃣ Install Dependencies

pip install -r requirements.txt

5️⃣ Run Migrations

python manage.py migrate

6️⃣ Start Server

python manage.py runserver

---

🌐 Usage

1. Register or log in as a user
2. Select fuel type and quantity
3. Enter delivery location
4. Place order
5. Track order and view transaction history

---

👨‍💼 Admin Access

- Manage users
- Approve/reject fuel orders
- Monitor transactions
- View delivery status

---

📂 Project Structure

fueljet/
│── manage.py
│── fueljet/        # Main project settings
│── app/            # Main application
│── templates/
│── static/
│── db.sqlite3

---

🔮 Future Enhancements

- 💳 Online Payment Integration
- 📱 Mobile App Version
- 🚚 Real-time Delivery Tracking
- 📊 Advanced Analytics Dashboard

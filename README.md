# 🍽️ Restaurant Order Management System

A Django-based backend application for managing restaurant menus, items, categories, orders, payments, and order history.
This project demonstrates clean API design, database modeling, and use of Django REST Framework.

---

# ⚙️ Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/Anjali0739/Restaurant_order_DB.git
   cd Restaurant_order_DB
2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate     # on Windows: venv\Scripts\activate
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
4. **Configure Database (Postgresql)**
   ```bash
   DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
    }
5. **Run migrations**
    ```bash
    python manage.py migrate 
6. **Start the development server**
   ```bash
   python manage.py runserver
7. **Access the API**
   Open your browser or Postman and visit:
   ```bash
   http://127.0.0.1:8000/

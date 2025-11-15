# Employee CRUD App

A simple Django-based CRUD (Create, Read, Update, Delete) application for managing employee records. This app allows administrators to add, view, edit, and delete employee details, including name, email, position, and salary. It includes a user-friendly interface with a navbar displaying the logged-in admin.

## Features
- **Employee Management**: Add, list, edit, and delete employees.
- **Responsive UI**: Built with DaisyUI for a clean, mobile-friendly design.
- **Database**: Uses Django's ORM with SQLite (easily switchable to PostgreSQL/MySQL).
- **Security**: CSRF protection on forms

## Technologies Used
- **Backend**: Django 5.2.8, Python 3.12
- **Frontend**: HTML, DaisyUI (Tailwind CSS framework)
- **Database**: SQLite (default)
- **Other**: Git for version control

## Installation and Setup

### Prerequisites
- Python 3.12 or higher
- Git (for cloning the repo)
- Virtual environment tool (e.g., venv)

### Steps
1. **Clone the Repository**:
git clone <your-repo-url> cd employee_project

2. **Create and Activate Virtual Environment**:
python -m venv venv source venv/bin/activate # On Windows: venv\Scripts\activate

3. **Install Dependencies**:
pip install django

4. **Run Migrations**:
python manage.py makemigrations 
python manage.py migrate

5. **Create a Superuser (Admin)**:
python manage.py createsuperuser
Follow prompts to set username, email, and password.

6. **Run the Server**:
python manage.py runserver
Visit `http://127.0.0.1:8000/` in your browser.

7. **Access the App**:
- Log in via `/accounts/login/` using your superuser credentials.
- Navigate to the home page to list employees.
- Use "Add an employee" to create new records.

## Usage
- **Home Page (`/`)**: Displays a list of all employees with edit/delete buttons (login required).
- **Add Employee (`/add/`)**: Form to add a new employee.
- **Edit Employee (`/edit/<id>/`)**: Update existing employee details.
- **Delete Employee (`/delete/<id>/`)**: Remove an employee (with confirmation).
- **Admin Panel**: Access Django's admin at `/admin/` for direct database management.

### API/URLs
- Main URLs are defined in `employee/urls.py` (e.g., `add_employee`, `edit_employee`).
- Use `@login_required` decorators in views for security.

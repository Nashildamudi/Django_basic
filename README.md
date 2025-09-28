# Django Employee Management System

A simple yet functional web application built with Django 5.2.6 for managing employee information. This project demonstrates basic CRUD operations, image handling, and responsive web design using Bootstrap.

## 🚀 Features

- **Employee Management**: Store and manage employee information including personal details, photos, and contact information
- **Employee Listing**: View all employees in a clean, responsive table format
- **Employee Details**: View detailed information about individual employees with their photos
- **Photo Upload**: Support for employee photo uploads with proper media handling
- **Responsive Design**: Bootstrap-powered responsive interface that works on desktop and mobile
- **Admin Interface**: Django admin panel for easy data management
- **Database Integration**: SQLite database with proper model relationships and data validation

## 📋 Project Structure

```
Django_basic/
├── mysite/                 # Main Django project directory
│   ├── __init__.py
│   ├── settings.py         # Project settings and configuration
│   ├── urls.py            # Main URL routing
│   ├── views.py           # Main application views
│   └── wsgi.py            # WSGI configuration
├── employees/             # Employee application
│   ├── __init__.py
│   ├── admin.py           # Admin interface configuration
│   ├── apps.py            # Application configuration
│   ├── models.py          # Employee data model
│   ├── views.py           # Employee-specific views
│   ├── urls.py            # Employee URL routing
│   └── migrations/        # Database migrations
├── templates/             # HTML templates
│   ├── home.html          # Employee listing page
│   └── employee_details.html  # Employee detail page
├── media/                 # User uploaded files (photos)
├── env/                   # Virtual environment
├── db.sqlite3             # SQLite database
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

## 🛠️ Technology Stack

- **Backend**: Django 5.2.6
- **Database**: SQLite3
- **Frontend**: HTML5, Bootstrap 5.3.8
- **Image Processing**: Pillow 11.3.0
- **Python Version**: 3.13.7

## 📦 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Nashildamudi/Django_basic.git
cd Django_basic
```

### Step 2: Create Virtual Environment

```bash
python -m venv env
```

### Step 3: Activate Virtual Environment

**On Windows:**
```bash
env\Scripts\activate
```

**On macOS/Linux:**
```bash
source env/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Database Setup

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🎯 Usage

### Accessing the Application

1. **Home Page**: `http://127.0.0.1:8000/` - View all employees
2. **Employee Details**: Click on any employee name to view detailed information
3. **Admin Panel**: `http://127.0.0.1:8000/admin/` - Manage employees (requires superuser)

### Adding Employees

1. Access the admin panel at `http://127.0.0.1:8000/admin/`
2. Login with superuser credentials
3. Click on "Employees" and then "Add Employee"
4. Fill in the employee information:
   - First Name
   - Last Name  
   - Photo (upload an image file)
   - Designation
   - Email Address (must be unique)
   - Phone Number
5. Save the employee record

### Viewing Employees

- The home page displays all employees in a table format
- Click on any employee's name to view their detailed profile
- Employee photos are displayed on the detail page

## 🗃️ Database Model

### Employee Model

The `Employee` model includes the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `First_name` | CharField(25) | Employee's first name |
| `Last_name` | CharField(25) | Employee's last name |
| `photo` | ImageField | Employee's profile photo |
| `designation` | CharField(25) | Job title/position |
| `email_address` | EmailField(25) | Email (unique) |
| `phone_nummber` | CharField(50) | Phone number (optional) |
| `created_at` | DateTimeField | Auto-generated creation timestamp |
| `updated_at` | DateTimeField | Auto-updated modification timestamp |

## 🔧 Configuration

### Key Settings

- **DEBUG**: Set to `True` for development
- **ALLOWED_HOSTS**: Set to `['*']` for development
- **STATIC_URL**: `/static/` for static files
- **MEDIA_URL**: `/media/` for uploaded files
- **DATABASE**: SQLite3 configuration

### Media Files

- Employee photos are stored in the `media/images/` directory
- Media files are served during development
- For production, configure a proper media server

## 🚦 API Endpoints

| URL | View | Description |
|-----|------|-------------|
| `/` | `home` | Display all employees |
| `/home/` | `home` | Alternative home page URL |
| `/employees/<int:pk>/` | `employee_details` | Employee detail page |
| `/admin/` | Django Admin | Admin interface |

## 🔒 Security Notes

⚠️ **Important**: This is a development setup. For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure proper `ALLOWED_HOSTS`
3. Use environment variables for secret keys
4. Set up proper media file serving
5. Configure HTTPS
6. Use a production database (PostgreSQL, MySQL)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👥 Author

**Nashil Damudi**
- GitHub: [@Nashildamudi](https://github.com/Nashildamudi)

## 🐛 Issues & Support

If you encounter any issues or have questions:

1. Check existing issues on GitHub
2. Create a new issue with detailed description
3. Include error messages and system information

## 📈 Future Enhancements

- [ ] Add employee search functionality
- [ ] Implement employee editing from frontend
- [ ] Add employee deletion with confirmation
- [ ] Export employee data to CSV/PDF
- [ ] Add employee categories/departments
- [ ] Implement user authentication and permissions
- [ ] Add REST API endpoints
- [ ] Implement pagination for large datasets
- [ ] Add employee performance tracking
- [ ] Integration with HR systems

## 📚 Learning Resources

This project is great for learning:

- Django fundamentals
- Model-View-Template (MVT) architecture
- Database relationships and migrations
- File uploads and media handling
- Bootstrap integration
- Admin interface customization

---

**Happy Coding!** 🚀
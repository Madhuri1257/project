# 🏥 Hospital Management System

A comprehensive Python full-stack web application for hospital management with role-based access control for patients, administrators, and doctors.

## ✨ Features

### 👤 **For Patients**
- View personal details (name, age, blood group, contact information)
- Access prescribed medications with dosage and instructions
- View medical history and doctor's diagnoses
- Check bills and payment status

### 👨‍⚕️ **For Doctors**
- View all patient records from administration
- Add medications and prescriptions for patients
- Record patient issues, symptoms, and diagnoses
- Track patient treatment history
- Manage patient consultations

### ⚙️ **For Administrators**
- Add, edit, and delete patient records
- Manage patient basic details (name, age, blood group, contact)
- View all registered patients
- Search and filter patient records

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: Flask-Login with password hashing
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Modern CSS with glassmorphism effects and responsive design

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Navigate to the project directory**
```bash
cd c:\Users\admin\OneDrive\Desktop\project
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv venv
```

3. **Activate the virtual environment**
```bash
# Windows
venv\Scripts\activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Initialize the database with sample data**
```bash
python database.py
```

6. **Run the application**
```bash
python app.py
```

7. **Access the application**
Open your browser and navigate to: `http://localhost:5000`

## 👥 Test Credentials

The database is pre-seeded with test accounts for each role:

| Role          | Email                    | Password    |
|---------------|--------------------------|-------------|
| Administrator | admin@hospital.com       | admin123    |
| Doctor        | doctor@hospital.com      | doctor123   |
| Patient       | patient@hospital.com     | patient123  |

## 📂 Project Structure

```
project/
├── app.py                  # Main Flask application
├── models.py               # Database models
├── auth.py                 # Authentication decorators
├── config.py               # Configuration settings
├── database.py             # Database initialization
├── requirements.txt        # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css      # Stylesheet
│   └── js/
│       └── main.js        # JavaScript functionality
└── templates/
    ├── base.html          # Base template
    ├── index.html         # Landing page
    ├── login.html         # Login page
    ├── signup.html        # Registration page
    ├── admin_dashboard.html      # Admin dashboard
    ├── doctor_dashboard.html     # Doctor dashboard
    └── patient_dashboard.html    # Patient dashboard
```

## 🗄️ Database Schema

### **User** (Base authentication)
- email, password_hash, role

### **Patient**
- name, age, blood_group, contact, address

### **Doctor**
- name, specialization, contact, license_number

### **Administrator**
- name, contact, department

### **Medication** (Doctor → Patient)
- medicine_name, dosage, frequency, duration, notes

### **PatientIssue** (Medical records)
- issue_description, diagnosis, severity, status

### **Bill** (Billing records)
- amount, description, category, status

## 🚀 Usage

### **Creating a New Account**
1. Click "Sign Up" from the homepage
2. Select your role (Patient/Doctor/Administrator)
3. Fill in the role-specific information
4. Submit to create your account

### **Administrator Workflow**
1. Login with admin credentials
2. View the patient list on the dashboard
3. Add new patients using the "+ Add Patient" button
4. Edit patient details by clicking "Edit"
5. Search for patients using the search bar

### **Doctor Workflow**
1. Login with doctor credentials
2. View the patient list
3. Click on a patient to select them
4. Add medications or record patient issues
5. Fill in the required details and submit

### **Patient Workflow**
1. Login with patient credentials
2. View your personal details on the dashboard
3. Check prescribed medications
4. Review medical history
5. View bills and payment status

## 🎨 Design Features

- **Modern UI**: Glassmorphism effects and gradient backgrounds
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Dark Theme**: Eye-friendly dark color scheme
- **Smooth Animations**: Elegant transitions and hover effects
- **Professional Typography**: Inter font family for clarity

## 🔒 Security Features

- Password hashing using Werkzeug
- Role-based access control
- Session management with Flask-Login
- Protected routes with authentication decorators
- Input validation on forms

## 🛡️ Future Enhancements

- Bill generation by administrators
- Patient-doctor assignment system
- Appointment scheduling
- Email notifications
- PDF prescription generation
- Advanced reporting and analytics
- Multi-language support

## 📝 License

This project is created for educational purposes.

## 👨‍💻 Author

Created as a comprehensive hospital management solution with modern web technologies.

---

**Note**: This is a development version. For production use, please:
- Change the SECRET_KEY in config.py
- Use PostgreSQL instead of SQLite
- Implement HTTPS
- Add comprehensive error handling
- Implement data backup strategies

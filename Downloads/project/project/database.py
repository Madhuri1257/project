from models import db, User, Patient, Doctor, Administrator, Medication, PatientIssue, Bill
from datetime import datetime

def init_db(app):
    """Initialize the database."""
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")

def seed_data(app):
    """Add sample data for testing."""
    with app.app_context():
        # Check if data already exists
        if User.query.first():
            print("Database already contains data. Skipping seed.")
            return
        
        # Create admin user
        admin_user = User(email='admin@hospital.com', role='admin')
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.flush()
        
        admin = Administrator(
            user_id=admin_user.id,
            name='Admin User',
            contact='1234567890',
            department='Administration'
        )
        db.session.add(admin)
        
        # Create doctor user
        doctor_user = User(email='doctor@hospital.com', role='doctor')
        doctor_user.set_password('doctor123')
        db.session.add(doctor_user)
        db.session.flush()
        
        doctor = Doctor(
            user_id=doctor_user.id,
            name='Dr. John Smith',
            specialization='General Physician',
            contact='9876543210',
            license_number='DOC12345'
        )
        db.session.add(doctor)
        
        # Create patient user
        patient_user = User(email='patient@hospital.com', role='patient')
        patient_user.set_password('patient123')
        db.session.add(patient_user)
        db.session.flush()
        
        patient = Patient(
            user_id=patient_user.id,
            name='Jane Doe',
            age=30,
            blood_group='O+',
            contact='5555555555',
            address='123 Main Street, City'
        )
        db.session.add(patient)
        db.session.flush()
        
        # Add sample medication
        medication = Medication(
            patient_id=patient.id,
            doctor_id=doctor.id,
            medicine_name='Paracetamol',
            dosage='500mg',
            frequency='3 times daily',
            duration='5 days',
            notes='Take after meals'
        )
        db.session.add(medication)
        
        # Add sample patient issue
        issue = PatientIssue(
            patient_id=patient.id,
            doctor_id=doctor.id,
            issue_description='Fever and headache',
            diagnosis='Common cold',
            severity='mild',
            status='resolved'
        )
        db.session.add(issue)
        
        # Add sample bill
        bill = Bill(
            patient_id=patient.id,
            amount=500.00,
            description='Consultation fee',
            category='consultation',
            status='paid',
            paid_date=datetime.utcnow()
        )
        db.session.add(bill)
        
        db.session.commit()
        print("Sample data seeded successfully!")
        print("\nTest Credentials:")
        print("Admin: admin@hospital.com / admin123")
        print("Doctor: doctor@hospital.com / doctor123")
        print("Patient: patient@hospital.com / patient123")

if __name__ == '__main__':
    from app import create_app
    app = create_app()
    init_db(app)
    seed_data(app)

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import config
from models import db, User, Patient, Doctor, Administrator, Medication, PatientIssue, Bill
from auth import admin_required, doctor_required, patient_required
from datetime import datetime

def create_app(config_name='default'):
    """Application factory."""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Routes
    @app.route('/')
    def index():
        """Landing page."""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        return render_template('index.html')
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """Login page."""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        
        if request.method == 'POST':
            email = request.form.get('email')
            password = request.form.get('password')
            
            user = User.query.filter_by(email=email).first()
            
            if user and user.check_password(password):
                login_user(user)
                flash(f'Welcome back, {email}!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid email or password.', 'danger')
        
        return render_template('login.html')
    
    @app.route('/signup', methods=['GET', 'POST'])
    def signup():
        """Signup page."""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        
        if request.method == 'POST':
            email = request.form.get('email')
            password = request.form.get('password')
            confirm_password = request.form.get('confirm_password')
            role = request.form.get('role')
            
            # Validation
            if User.query.filter_by(email=email).first():
                flash('Email already registered.', 'danger')
                return redirect(url_for('signup'))
            
            if password != confirm_password:
                flash('Passwords do not match.', 'danger')
                return redirect(url_for('signup'))
            
            if role not in ['patient', 'doctor', 'admin']:
                flash('Invalid role selected.', 'danger')
                return redirect(url_for('signup'))
            
            # Create user
            user = User(email=email, role=role)
            user.set_password(password)
            db.session.add(user)
            db.session.flush()
            
            # Create role-specific record
            if role == 'patient':
                patient = Patient(
                    user_id=user.id,
                    name=request.form.get('name'),
                    age=int(request.form.get('age')),
                    blood_group=request.form.get('blood_group'),
                    contact=request.form.get('contact'),
                    address=request.form.get('address', '')
                )
                db.session.add(patient)
            elif role == 'doctor':
                doctor = Doctor(
                    user_id=user.id,
                    name=request.form.get('name'),
                    specialization=request.form.get('specialization'),
                    contact=request.form.get('contact'),
                    license_number=request.form.get('license_number', '')
                )
                db.session.add(doctor)
            elif role == 'admin':
                admin = Administrator(
                    user_id=user.id,
                    name=request.form.get('name'),
                    contact=request.form.get('contact'),
                    department=request.form.get('department', 'General')
                )
                db.session.add(admin)
            
            db.session.commit()
            flash('Account created successfully! Please log in.', 'success')
            return redirect(url_for('login'))
        
        return render_template('signup.html')
    
    @app.route('/logout')
    @login_required
    def logout():
        """Logout user."""
        logout_user()
        flash('You have been logged out.', 'info')
        return redirect(url_for('index'))
    
    @app.route('/dashboard')
    @login_required
    def dashboard():
        """Redirect to appropriate dashboard based on role."""
        if current_user.role == 'admin':
            return redirect(url_for('admin_dashboard'))
        elif current_user.role == 'doctor':
            return redirect(url_for('doctor_dashboard'))
        elif current_user.role == 'patient':
            return redirect(url_for('patient_dashboard'))
        else:
            flash('Invalid user role.', 'danger')
            return redirect(url_for('index'))
    
    # Admin Routes
    @app.route('/admin/dashboard')
    @admin_required
    def admin_dashboard():
        """Administrator dashboard."""
        patients = Patient.query.all()
        return render_template('admin_dashboard.html', patients=patients)
    
    @app.route('/admin/patient/add', methods=['POST'])
    @admin_required
    def add_patient():
        """Add new patient."""
        try:
            # Create user account for patient
            email = request.form.get('email')
            password = request.form.get('password', 'patient123')  # Default password
            
            if User.query.filter_by(email=email).first():
                flash('Email already exists.', 'danger')
                return redirect(url_for('admin_dashboard'))
            
            user = User(email=email, role='patient')
            user.set_password(password)
            db.session.add(user)
            db.session.flush()
            
            patient = Patient(
                user_id=user.id,
                name=request.form.get('name'),
                age=int(request.form.get('age')),
                blood_group=request.form.get('blood_group'),
                contact=request.form.get('contact'),
                address=request.form.get('address', '')
            )
            db.session.add(patient)
            db.session.commit()
            flash(f'Patient {patient.name} added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding patient: {str(e)}', 'danger')
        
        return redirect(url_for('admin_dashboard'))
    
    @app.route('/admin/patient/edit/<int:patient_id>', methods=['POST'])
    @admin_required
    def edit_patient(patient_id):
        """Edit patient details."""
        patient = Patient.query.get_or_404(patient_id)
        
        try:
            patient.name = request.form.get('name')
            patient.age = int(request.form.get('age'))
            patient.blood_group = request.form.get('blood_group')
            patient.contact = request.form.get('contact')
            patient.address = request.form.get('address', '')
            
            db.session.commit()
            flash(f'Patient {patient.name} updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating patient: {str(e)}', 'danger')
        
        return redirect(url_for('admin_dashboard'))
    
    @app.route('/admin/patient/delete/<int:patient_id>', methods=['POST'])
    @admin_required
    def delete_patient(patient_id):
        """Delete patient."""
        patient = Patient.query.get_or_404(patient_id)
        
        try:
            user = patient.user
            db.session.delete(patient)
            db.session.delete(user)
            db.session.commit()
            flash('Patient deleted successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error deleting patient: {str(e)}', 'danger')
        
        return redirect(url_for('admin_dashboard'))
    
    # Doctor Routes
    @app.route('/doctor/dashboard')
    @doctor_required
    def doctor_dashboard():
        """Doctor dashboard."""
        doctor = Doctor.query.filter_by(user_id=current_user.id).first()
        patients = Patient.query.all()
        return render_template('doctor_dashboard.html', doctor=doctor, patients=patients)
    
    @app.route('/doctor/patient/<int:patient_id>')
    @doctor_required
    def view_patient(patient_id):
        """View patient details."""
        patient = Patient.query.get_or_404(patient_id)
        medications = Medication.query.filter_by(patient_id=patient_id).order_by(Medication.prescribed_date.desc()).all()
        issues = PatientIssue.query.filter_by(patient_id=patient_id).order_by(PatientIssue.recorded_date.desc()).all()
        return render_template('patient_details.html', patient=patient, medications=medications, issues=issues)
    
    @app.route('/doctor/medication/add', methods=['POST'])
    @doctor_required
    def add_medication():
        """Add medication for patient."""
        doctor = Doctor.query.filter_by(user_id=current_user.id).first()
        
        try:
            medication = Medication(
                patient_id=int(request.form.get('patient_id')),
                doctor_id=doctor.id,
                medicine_name=request.form.get('medicine_name'),
                dosage=request.form.get('dosage'),
                frequency=request.form.get('frequency'),
                duration=request.form.get('duration'),
                notes=request.form.get('notes', '')
            )
            db.session.add(medication)
            db.session.commit()
            flash('Medication added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding medication: {str(e)}', 'danger')
        
        return redirect(url_for('doctor_dashboard'))
    
    @app.route('/doctor/issue/add', methods=['POST'])
    @doctor_required
    def add_issue():
        """Record patient issue."""
        doctor = Doctor.query.filter_by(user_id=current_user.id).first()
        
        try:
            issue = PatientIssue(
                patient_id=int(request.form.get('patient_id')),
                doctor_id=doctor.id,
                issue_description=request.form.get('issue_description'),
                diagnosis=request.form.get('diagnosis', ''),
                severity=request.form.get('severity', 'mild'),
                status='active'
            )
            db.session.add(issue)
            db.session.commit()
            flash('Patient issue recorded successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error recording issue: {str(e)}', 'danger')
        
        return redirect(url_for('doctor_dashboard'))
    
    # Patient Routes
    @app.route('/patient/dashboard')
    @patient_required
    def patient_dashboard():
        """Patient dashboard."""
        patient = Patient.query.filter_by(user_id=current_user.id).first()
        medications = Medication.query.filter_by(patient_id=patient.id).order_by(Medication.prescribed_date.desc()).all()
        bills = Bill.query.filter_by(patient_id=patient.id).order_by(Bill.created_date.desc()).all()
        issues = PatientIssue.query.filter_by(patient_id=patient.id).order_by(PatientIssue.recorded_date.desc()).all()
        
        return render_template('patient_dashboard.html', 
                             patient=patient, 
                             medications=medications, 
                             bills=bills,
                             issues=issues)
    
    return app

if __name__ == '__main__':
    app = create_app('development')
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)

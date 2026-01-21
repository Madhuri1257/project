from functools import wraps
from flask import redirect, url_for, flash
from flask_login import current_user

def login_required_with_role(role):
    """Decorator to require login and specific role."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Please log in to access this page.', 'warning')
                return redirect(url_for('login'))
            if current_user.role != role:
                flash('You do not have permission to access this page.', 'danger')
                return redirect(url_for('dashboard'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def admin_required(f):
    """Decorator to require administrator role."""
    return login_required_with_role('admin')(f)

def doctor_required(f):
    """Decorator to require doctor role."""
    return login_required_with_role('doctor')(f)

def patient_required(f):
    """Decorator to require patient role."""
    return login_required_with_role('patient')(f)

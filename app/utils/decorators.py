from functools import wraps
from flask_login import current_user
from flask import redirect, url_for, flash

def role_required(role_name):
    def wrapper(fn):
        @wraps(fn)
        def decorated_view(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for("auth.login"))

            if current_user.role.name != role_name:
                flash("Unauthorized access", "danger")
                return redirect(url_for("dashboard.index"))

            return fn(*args, **kwargs)
        return decorated_view
    return wrapper

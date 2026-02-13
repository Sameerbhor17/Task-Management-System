from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Task, User

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/admin")
@login_required
def admin_dashboard():
    if current_user.role.name != "admin":
        return "Access Denied", 403

    users_count = User.query.count()
    tasks_count = Task.query.count()
    completed_count = Task.query.filter_by(status="completed").count()
    pending_count = Task.query.filter_by(status="pending").count()

    tasks = (
        Task.query
        .join(User, Task.assigned_to == User.id, isouter=True)
        .order_by(Task.created_at.desc())
        .all()
    )

    users = User.query.all()

    return render_template(
        "admin/dashboard.html",
        users_count=users_count,
        tasks_count=tasks_count,
        completed_count=completed_count,
        pending_count=pending_count,
        tasks=tasks,
        users=users
    )

@dashboard_bp.route("/learner")
@login_required
def learner_dashboard():
    tasks = Task.query.filter_by(assigned_to=current_user.id).all()
    return render_template("learner/dashboard.html", tasks=tasks)

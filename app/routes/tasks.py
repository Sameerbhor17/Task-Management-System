from app.extensions import db, mail
from app.models import Task, User
from app.utils.decorators import role_required
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from flask_mail import Message

tasks_bp = Blueprint("tasks", __name__, url_prefix="/tasks")

# CREATE TASK
@tasks_bp.route("/create", methods=["POST"])
@login_required
@role_required("admin")
def create():

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()

    # MULTI USER (checkbox list)
    assigned_users = request.form.getlist("assigned_users")
    single_user = request.form.get("assigned_to")

    # VALIDATION
    if not title:
        return render_template(
            "components/_form_message.html",
            error="Title is required"
        ), 400

    if not assigned_users and not single_user:
        return render_template(
            "components/_form_message.html",
            error="Please select at least one user"
        ), 400

    # CREATE TASKS
    created_count = 0

    # MULTI ASSIGN
    if assigned_users:
        for uid in assigned_users:
            task = Task(
                title=title,
                description=description,
                assigned_to=int(uid),
                status="pending"
            )
            db.session.add(task)
            created_count += 1

    # SINGLE ASSIGN (backward compatible)
    elif single_user:
        task = Task(
            title=title,
            description=description,
            assigned_to=int(single_user),
            status="pending"
        )
        db.session.add(task)
        created_count = 1
    db.session.commit()

    # HTMX RESPONSE
    return render_template(
        "components/_form_message.html",
        success=f"{created_count} task(s) created successfully"
    ), 200, {
        "HX-Trigger": "taskChanged"
    }

# GET TASK DETAILS
@tasks_bp.route("/get/<int:id>")
@login_required
@role_required("admin")
def get_task(id):
    base_task = Task.query.get_or_404(id)
    # Fetch all tasks with same title (grouped task)
    tasks = Task.query.filter_by(title=base_task.title).all()
    assigned_ids = [t.assigned_to for t in tasks]
    users = User.query.all()

    return {
        "id": base_task.id,
        "title": base_task.title,
        "description": base_task.description or "",
        "assigned_ids": assigned_ids,
        "users": [{"id": u.id, "name": u.full_name} for u in users]
    }

# UPDATE TASK
@tasks_bp.route("/update/<int:id>", methods=["POST"])
@login_required
@role_required("admin")
def update(id):
    base_task = Task.query.get_or_404(id)
    title = base_task.title
    description = request.form.get("description", "").strip()
    # Selected users from form
    selected_users = request.form.getlist("assigned_users")
    selected_users = list(map(int, selected_users)) if selected_users else []
    # Fetch all existing tasks for this title
    existing_tasks = Task.query.filter_by(title=title).all()
    existing_user_ids = [t.assigned_to for t in existing_tasks]
    print("DEBUG Selected:", selected_users)
    print("DEBUG Existing:", existing_user_ids)
    # UPDATE EXISTING
    for t in existing_tasks:
        if t.assigned_to in selected_users:
            t.description = description

    new_users = set(selected_users) - set(existing_user_ids)
    for uid in new_users:
        db.session.add(Task(
            title=title,
            description=description,
            assigned_to=uid,
            status="pending"
        ))
    # DELETE REMOVED USERS
    removed_users = set(existing_user_ids) - set(selected_users)

    if removed_users:
        Task.query.filter(
            Task.title == title,
            Task.assigned_to.in_(list(removed_users))
        ).delete(synchronize_session=False)
    db.session.commit()
    return "", 204, {"HX-Trigger": "taskChanged"}

# DELETE
@tasks_bp.route("/delete/<int:id>", methods=["DELETE"])
@login_required
@role_required("admin")
def delete(id):
    task = Task.query.get_or_404(id)

    db.session.delete(task)
    db.session.commit()
    return "", 204, {
        "HX-Trigger": "taskChanged"
    }

# COMPLETE TASK
@tasks_bp.route("/complete/<int:id>", methods=["POST"])
@login_required
def complete_task(id):
    task = Task.query.get_or_404(id)
    if task.assigned_to != current_user.id:
        return "Access Denied", 403
    task.status = "completed"
    db.session.commit()
    return "", 204, {"HX-Trigger": "taskChanged"}

@tasks_bp.route("/cancel/<int:id>", methods=["POST"])
@login_required
def cancel_task(id):
    task = Task.query.get_or_404(id)
    if task.assigned_to != current_user.id:
        return "Access Denied", 403

    reason = request.form.get("cancel_reason", "").strip()
    task.status = "cancelled"
    db.session.commit()

    msg = Message(
        subject="Plexa TMS - Task Assignment Cancellation",
        recipients=["samir.bhor@paexskin.com"]
    )

    msg.html = f"""
<div style="font-family: Arial, Helvetica, sans-serif; font-size: 14px; color: #333; line-height: 1.6;">
    <p>Hello Admin,</p>
    <p>
        This is to inform you that <b>{current_user.full_name}</b> has requested to cancel the task assignment. 
        Please review the details below:
    </p>
    <table style="border-collapse: collapse; width: 100%; max-width: 600px; margin-top: 10px; font-size: 14px;">
        <tr style="background-color: #f4f4f4;">
            <th style="border: 1px solid #ddd; padding: 8px; text-align: left;">User Full Name</th>
            <th style="border: 1px solid #ddd; padding: 8px; text-align: left;">Task Title</th>
            <th style="border: 1px solid #ddd; padding: 8px; text-align: left;">Cancellation Reason</th>
        </tr>
        <tr>
            <td style="border: 1px solid #ddd; padding: 8px;">{current_user.full_name}</td>
            <td style="border: 1px solid #ddd; padding: 8px;">{task.title}</td>
            <td style="border: 1px solid #ddd; padding: 8px;">{reason}</td>
        </tr>
    </table>
    <p style="margin-top: 15px;">
        Kindly review the request and take the necessary action as per internal task management policies.
    </p>
    <p>
        Regards,<br>
        <b>Plexa TMS System</b><br>
        <span style="font-size: 12px; color: #777;">This is an automated notification. Please do not reply.</span>
    </p>
</div>
"""

    mail.send(msg)
    return "", 204, {"HX-Trigger": "taskChanged"}

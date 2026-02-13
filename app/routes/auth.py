from app.extensions import db, mail
from app.models.user import User
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from flask_mail import Message

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/", methods=["GET", "POST"])
def login():
    # already logged in
    if current_user.is_authenticated:
        if current_user.role.name == "admin":
            return redirect("/admin")
        return redirect("/learner")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            if user.role.name == "admin":
                return redirect("/admin")
            return redirect("/learner")

        flash("Invalid login, please try again", "danger")
    return render_template("auth/login.html")

@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        username = request.form.get("username")
        user = User.query.filter_by(username=username).first()

        # send mail only if user exists
        if user:

            full_name = f"{user.firstname} {user.lastname}"
            role_map = {
                1: "Admin",
                2: "Learner"
            }
            current_role = role_map.get(user.role_id, "Unknown")

            msg = Message(
                subject="Plexa TMS - Password Reset Request",
                recipients=["samir.bhor@paexskin.com"]
            )

            msg.html = f"""
<p>Hello Admin,</p>

<p>A password reset was requested for the following user:</p>

<table style="border-collapse: collapse; font-family: Arial, sans-serif; font-size: 14px;">
    <tr style="border: 1px solid #000;">
        <td style="padding:6px 10px; font-weight:bold;">User Full Name</td>
        <td style="padding:6px 10px; font-weight:bold; border: 1px solid #000;">Username</td>
        <td style="padding:6px 10px; font-weight:bold; border: 1px solid #000;">Current Role</td>
    </tr>
    <tr style="border: 1px solid #000;">
        <td style="padding:6px 10px; border: 1px solid #000;">{full_name}</td>
        <td style="padding:6px 10px; border: 1px solid #000;">{user.username}</td>
        <td style="padding:6px 10px; border: 1px solid #000;">{current_role}</td>
    </tr>
</table>
<p>Please assist the user in resetting the password. Thank You!</p>
<p>Regards,<br>Plexa TMS System</p>
"""

            mail.send(msg)
        return render_template("auth/login.html", show_reset_success=True)
    return render_template("auth/login.html", show_reset=True)

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return render_template("auth/logout.html")

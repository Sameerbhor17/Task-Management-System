from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.task import Task

api_bp = Blueprint("api", __name__, url_prefix="/api")

@api_bp.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([
        {
            "id": t.id,
            "title": t.title,
            "status": t.status
        } for t in tasks
    ])

@api_bp.route("/tasks/<int:id>", methods=["GET"])
def get_task(id):
    task = Task.query.get_or_404(id)
    return jsonify({
        "id": task.id,
        "title": task.title,
        "status": task.status
    })

@api_bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.json
    task = Task(title=data["title"], description=data["description"], assigned_to=data["assigned_to"], status=data.get("status", "pending"))
    db.session.add(task)
    db.session.commit()
    return jsonify({"message": "Task created", "id": task.id}), 201

@api_bp.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):
    task = Task.query.get_or_404(id)
    data = request.json
    task.status = data.get("status", task.status)
    db.session.commit()
    return jsonify({"message": "Task updated", "id": task.id})

@api_bp.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted", "id": task.id})

from datetime import datetime
from app.extensions import db

class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default="pending")
    assigned_to = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user = db.relationship("User", backref="tasks")

    def __repr__(self):
        return f"<Task {self.title}>"

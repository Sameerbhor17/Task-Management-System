from faker import Faker
from app.extensions import db
from app.models.role import Role
from app.models.user import User

fake = Faker()

def seed():

    admin_role = Role(name="admin")
    learner_role = Role(name="learner")

    db.session.add_all([admin_role, learner_role])
    db.session.commit()

    admin = User(
        firstname="System",
        lastname="Admin",
        username="admin",
        role=admin_role
    )
    admin.set_password("admin123")

    db.session.add(admin)

    for _ in range(5):
        u = User(
            firstname=fake.first_name(),
            lastname=fake.last_name(),
            username=fake.user_name(),
            role=learner_role
        )
        u.set_password("1234")
        db.session.add(u)
    db.session.commit()

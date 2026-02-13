#PLEXA TMS ( Task Management System )

A practical Task Management System built to explore Flask backend architecture, Jinja templating, PostgreSQL integration, REST API development, and dynamic UI updates using HTMX.

This project was developed as a hands-on learning exercise to understand real-world Flask application structure rather than building a basic demo.

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#TECH Stack Used in Development -

    *Backend:
    - Flask
    - Blueprints
    - SQLAlchemy ORM
    - PostgreSQL
    - Alembic (Migrations)

    *Frontend:
    - Jinja2 Templates
    - HTML/CSS/JavaScript
    - HTMX (partial page updates)

    *Tools:
    - Postman (API testing)
    - python-dotenv
    - Flask-Migrate

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Project Features

1. Authentication
    - Login / Logout
    - Session-based authentication
    - Role-based access control
    - Forgot Password? Functionality - This will trigger an email to Admin with subject: Plexa TMS - Password Reset Request

2. Task Management
    I) Admin Can -
        - Create New task
        - Update existing tasks (View/Edit Task)
        - Delete tasks (Delete Task)
        - View Tasks for all users from Admin dashboard
    II) Learner Can -
        - View Their Assigned Tasks
        - Complete their tasks  (Complete Task)
        - Cancel their task assignment by providing appropriate Cancellation Reason - This will trigger an email to Admin with subject: Plexa TMS - Task Assignment Cancellation (Cancel Task Assignment)
        - Delete Cancelled Tasks  (Delete Task)

3. Dashboards
    I) Admin dashboard
        - Total Users
        - Total Tasks
        - Completed Tasks
        - Pending Tasks
        - Task Table

    II) Learner dashboard
        - Total Tasks
        - Pending Tasks
        - Completed Tasks
        - Cancelled Tasks
        - Task Table

4. Database
    - PostgreSQL integration
    - SQLAlchemy models
    - Relationships
    - Alembic migrations

5. APIs
    - REST CRUD endpoints
    - JSON responses
    - Postman tested

6. UI/UX
    - Reusable Jinja layouts
    - Partial templates
    - Dynamic updates using HTMX
    - No full page reloads

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Concepts Practiced

    - Flask project architecture
    - Blueprints & modular routing
    - Template inheritance
    - ORM modeling
    - REST API development
    - Form handling & validation
    - Partial page updates
    - Real-world CRUD design

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Setup Instructions

1. Clone project: tms-app

2. Create virtual environment
    - python -m venv venv
    - venv\Scripts\activate

3. Install dependencies
    - pip install -r requirements.txt

4. Create POSTGRE SQL DB Connection
    - Create DB in pgAdmin - 
        DATABASE NAME - tmsdb

    - Migrations Commands - 
        flask db init
        flask db migrate -m "init tables"
        flask db upgrade

5. Seed the database with initial data
    - Run Below Command:
        flask shell

    - Seed the database:
        from app.seeders.seed import seed
        seed()

6. run the application inside a virtual environment - 
    - python run.py

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#API Testing - Used the included Postman collection to test:
    - Create task
    - Get tasks
    - Update task
    - Delete task

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Learning Outcome
This project helped in:
    - Understanding real Flask architecture
    - Building scalable backend services
    - Working with PostgreSQL in production style
    - Creating reusable UI templates
    - Developing and testing REST APIs
    - Improving user experience with partial updates

---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

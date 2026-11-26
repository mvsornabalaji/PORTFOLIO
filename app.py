import os
from flask import Flask, render_template
from sqlalchemy.exc import OperationalError
from config import Config
from models import db
from models.user import User
from models.project import Project
from models.message import Message
from models.skill import Skill
from routes.main import main_bp
from routes.contact import contact_bp
from routes.admin import admin_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(admin_bp)

    # Error Handlers
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('base.html', error_code=404, error_message="Page Not Found"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template('base.html', error_code=500, error_message="Internal Server Error"), 500

    # Auto Database Initialization & Data Seeding
    with app.app_context():
        try:
            db.create_all()
        except OperationalError as exc:
            raise RuntimeError(
                "Could not connect to MySQL. Check that MySQL is running and that "
                "MYSQL_HOST, MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD, and "
                f"MYSQL_DATABASE in .env are correct. Database reported: {exc.orig}"
            ) from None

        # Ensure the configured admin user exists and matches the current credentials.
        admin = User.query.filter_by(username=app.config['ADMIN_USERNAME']).first()
        if admin is None:
            admin = User(username=app.config['ADMIN_USERNAME'])
            db.session.add(admin)
            print(f"[*] Admin user '{app.config['ADMIN_USERNAME']}' created automatically.")
        admin.set_password(app.config['ADMIN_PASSWORD'])
        print(f"[*] Admin credentials synced for '{app.config['ADMIN_USERNAME']}'.")

        # Seed Skills if empty
        if Skill.query.count() == 0:
            initial_skills = [
                # Frontend
                Skill(name="HTML5", category="Frontend", percentage=95, icon="fab fa-html5"),
                Skill(name="CSS3", category="Frontend", percentage=90, icon="fab fa-css3-alt"),
                Skill(name="JavaScript", category="Frontend", percentage=88, icon="fab fa-js-square"),
                Skill(name="Bootstrap", category="Frontend", percentage=90, icon="fab fa-bootstrap"),
                Skill(name="AngularJS", category="Frontend", percentage=75, icon="fab fa-angular"),
                # Backend
                Skill(name="Python", category="Backend", percentage=92, icon="fab fa-python"),
                Skill(name="Flask", category="Backend", percentage=90, icon="fas fa-pepper-hot"),
                Skill(name="Django", category="Backend", percentage=82, icon="fas fa-cubes"),
                Skill(name="PHP", category="Backend", percentage=85, icon="fab fa-php"),
                # Database
                Skill(name="MySQL", category="Database", percentage=88, icon="fas fa-database"),
                Skill(name="SQLite", category="Database", percentage=92, icon="fas fa-server"),
                # Other
                Skill(name="Git", category="Other", percentage=88, icon="fab fa-git-alt"),
                Skill(name="GitHub", category="Other", percentage=90, icon="fab fa-github"),
                Skill(name="VS Code", category="Other", percentage=95, icon="fas fa-code"),
                # Railway Signalling
                Skill(name="TCAS / Kavach", category="Railway Signalling", percentage=45, icon="fas fa-train"),
                Skill(name="Electronic Interlocking (EI)", category="Railway Signalling", percentage=30, icon="fas fa-microchip"),
                Skill(name="Railway Signalling Systems", category="Railway Signalling", percentage=20, icon="fas fa-subway"),
                Skill(name="System Verification & Testing", category="Railway Signalling", percentage=70, icon="fas fa-vial")
            ]
            db.session.add_all(initial_skills)
            print("[*] Initial skills seeded.")

        # Seed Projects if empty
        if Project.query.count() == 0:
            initial_projects = [
                Project(
                    title="HRMS Pro – Human Resource Management System",
                    description="Comprehensive HR & Employee Record Management platform with payroll, attendance, and performance tracking.",
                    technologies="PHP, MySQL, HTML5, CSS3, JavaScript, Bootstrap",
                    category="PHP",
                    features="Admin login & authorization\nEmployee record management\nAttendance tracking system\nAutomated payroll calculation\nLeave management workflow\nPerformance evaluation reports\nEmployee self-service dashboard",
                    image="project_hrms.jpg",
                    github_url="https://github.com/mvsornabalaji",
                    demo_url="https://github.com/mvsornabalaji"
                ),
                Project(
                    title="Workflow Management System",
                    description="Enterprise workflow automation engine featuring role-based access control, task dispatching, and dynamic reporting.",
                    technologies="Python, Flask, MySQL, HTML5, CSS3, JavaScript",
                    category="Python",
                    features="Secure user authentication & sessions\nDynamic workflow creation & routing\nTask assignment & progress tracking\nReal-time notifications engine\nInteractive reporting dashboard\nRole-based access control (RBAC)",
                    image="project_workflow.jpg",
                    github_url="https://github.com/mvsornabalaji",
                    demo_url="https://github.com/mvsornabalaji"
                ),
                Project(
                    title="Vehicle Breakdown Assistance System",
                    description="On-demand emergency roadside assistance web app connecting stranded drivers with nearest service providers.",
                    technologies="Python, Django, HTML5, CSS3, JavaScript",
                    category="Python",
                    features="Instant roadside assistance request filing\nDriver & service-provider dispatching\nReal-time GPS request handling\nRequest status updates & tracking\nUser request history dashboard\nProvider management portal",
                    image="project_breakdown.jpg",
                    github_url="https://github.com/mvsornabalaji",
                    demo_url="https://github.com/mvsornabalaji"
                ),
            
                Project(
                    title="Fit Life Gym Management System",
                    description="All-in-one gym administration system handling member registrations, class scheduling, billing, and workout logs.",
                    technologies="PHP, MySQL, HTML5, CSS3, JavaScript, Bootstrap",
                    category="PHP",
                    features="Admin operational management\nMember membership records\nMembership package management\nPayment handling & invoice generation\nPersonalized workout schedule creator\nClass & session booking management",
                    image="project_gym.jpg",
                    github_url="https://github.com/mvsornabalaji",
                    demo_url="https://github.com/mvsornabalaji"
                )
            ]
            db.session.add_all(initial_projects)
            print("[*] Initial projects seeded.")

        db.session.commit()

    return app

app = create_app()

if __name__ == '__main__':
    print("Starting Sorna Balaji Portfolio Server at http://127.0.0.1:5000 ...")
    app.run(host='127.0.0.1', port=5000, debug=True)

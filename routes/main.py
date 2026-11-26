import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from flask import Blueprint, render_template, send_from_directory, current_app
from models.project import Project
from models.skill import Skill

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    projects = Project.query.order_by(Project.id.asc()).all()
    skills = Skill.query.order_by(Skill.id.asc()).all()

    skills_by_cat = {
        'Frontend': [s for s in skills if s.category == 'Frontend'],
        'Backend': [s for s in skills if s.category == 'Backend'],
        'Database': [s for s in skills if s.category == 'Database'],
        'Other': [s for s in skills if s.category == 'Other'],
        'Railway': [s for s in skills if s.category == 'Railway Signalling']
    }

    return render_template(
        'index.html',
        projects=projects,
        skills_by_cat=skills_by_cat
    )


# Download Resume
@main_bp.route('/resume/download')
def download_resume():
    return send_from_directory(
        current_app.static_folder + '/resume',
        'Sorna balaji.pdf',
        as_attachment=True
    )


# View Resume
@main_bp.route('/resume/view')
def view_resume():
    return send_from_directory(
        current_app.static_folder + '/resume',
        'Sorna balaji.pdf',
        as_attachment=False
    )


@main_bp.route('/robots.txt')
def robots():
    return send_from_directory(
        'templates',
        'robots.txt',
        mimetype='text/plain'
    )


@main_bp.route('/sitemap.xml')
def sitemap():
    return send_from_directory(
        'templates',
        'sitemap.xml',
        mimetype='application/xml'
    )
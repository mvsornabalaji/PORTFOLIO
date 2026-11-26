import sys
from pathlib import Path
from functools import wraps

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from models import db
from models.user import User
from models.project import Project
from models.message import Message
from models.skill import Skill


admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_user_id' not in session:
            flash('Please log in to access the admin dashboard.', 'warning')
            return redirect(url_for('admin.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'admin_user_id' in session:
        return redirect(url_for('admin.dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session['admin_user_id'] = user.id
            session['admin_username'] = user.username
            flash('Welcome back, Admin!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid username or password. Please try again.', 'danger')
            
    return render_template('login.html')


@admin_bp.route('/logout')
def logout():
    session.pop('admin_user_id', None)
    session.pop('admin_username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin.login'))

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    projects = Project.query.order_by(Project.id.desc()).all()
    messages = Message.query.order_by(Message.id.desc()).all()
    skills = Skill.query.order_by(Skill.id.asc()).all()
    
    stats = {
        'total_projects': len(projects),
        'total_messages': len(messages),
        'total_skills': len(skills)
    }
    
    return render_template('admin_dashboard.html', projects=projects, messages=messages, skills=skills, stats=stats)

@admin_bp.route('/messages/delete/<int:id>', methods=['POST'])
@login_required
def delete_message(id):
    msg = Message.query.get_or_404(id)
    try:
        db.session.delete(msg)
        db.session.commit()
        flash('Message deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Failed to delete message.', 'danger')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/projects/add', methods=['POST'])
@login_required
def add_project():
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    technologies = request.form.get('technologies', '').strip()
    category = request.form.get('category', 'Python').strip()
    features = request.form.get('features', '').strip()
    image = request.form.get('image', 'default_project.jpg').strip()
    github_url = request.form.get('github_url', '').strip()
    demo_url = request.form.get('demo_url', '').strip()
    
    if not title or not description or not technologies:
        flash('Title, Description, and Technologies are required fields.', 'danger')
        return redirect(url_for('admin.dashboard'))
        
    try:
        proj = Project(
            title=title,
            description=description,
            technologies=technologies,
            category=category,
            features=features,
            image=image or 'default_project.jpg',
            github_url=github_url,
            demo_url=demo_url
        )
        db.session.add(proj)
        db.session.commit()
        flash('Project added successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error adding project.', 'danger')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/projects/edit/<int:id>', methods=['POST'])
@login_required
def edit_project(id):
    proj = Project.query.get_or_404(id)
    proj.title = request.form.get('title', proj.title).strip()
    proj.description = request.form.get('description', proj.description).strip()
    proj.technologies = request.form.get('technologies', proj.technologies).strip()
    proj.category = request.form.get('category', proj.category).strip()
    proj.features = request.form.get('features', proj.features).strip()
    proj.image = request.form.get('image', proj.image).strip()
    proj.github_url = request.form.get('github_url', proj.github_url).strip()
    proj.demo_url = request.form.get('demo_url', proj.demo_url).strip()
    
    try:
        db.session.commit()
        flash('Project updated successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error updating project.', 'danger')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/projects/delete/<int:id>', methods=['POST'])
@login_required
def delete_project(id):
    proj = Project.query.get_or_404(id)
    try:
        db.session.delete(proj)
        db.session.commit()
        flash('Project deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting project.', 'danger')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/skills/add', methods=['POST'])
@login_required
def add_skill():
    name = request.form.get('name', '').strip()
    category = request.form.get('category', 'Frontend').strip()
    percentage = int(request.form.get('percentage', 85))
    icon = request.form.get('icon', 'fas fa-code').strip()
    
    if not name:
        flash('Skill name is required.', 'danger')
        return redirect(url_for('admin.dashboard'))
        
    try:
        skill = Skill(name=name, category=category, percentage=percentage, icon=icon)
        db.session.add(skill)
        db.session.commit()
        flash('Skill added successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error adding skill.', 'danger')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/skills/delete/<int:id>', methods=['POST'])
@login_required
def delete_skill(id):
    skill = Skill.query.get_or_404(id)
    try:
        db.session.delete(skill)
        db.session.commit()
        flash('Skill deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting skill.', 'danger')
    return redirect(url_for('admin.dashboard'))

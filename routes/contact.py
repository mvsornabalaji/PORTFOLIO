import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import re
from flask import Blueprint, request, jsonify
from models import db
from models.message import Message

contact_bp = Blueprint('contact', __name__)

EMAIL_REGEX = re.compile(r"^[^@]+@[^@]+\.[^@]+$")

@contact_bp.route('/contact', methods=['POST'])
def handle_contact():
    data = request.get_json() or request.form
    
    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip()
    phone = (data.get('phone') or '').strip()
    subject = (data.get('subject') or '').strip()
    message = (data.get('message') or '').strip()
    
    errors = []
    if not name:
        errors.append("Name is required.")
    if not email or not EMAIL_REGEX.match(email):
        errors.append("A valid email address is required.")
    if not message or len(message) < 5:
        errors.append("Message must be at least 5 characters long.")
        
    if errors:
        return jsonify({'success': False, 'errors': errors}), 400
        
    try:
        new_msg = Message(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        db.session.add(new_msg)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Thank you! Your message has been sent successfully.'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'errors': ['An unexpected database error occurred. Please try again.']}), 500

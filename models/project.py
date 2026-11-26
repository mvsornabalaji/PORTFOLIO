from datetime import datetime
from models import db

class Project(db.Model):
    __tablename__ = 'projects'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    technologies = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(50), nullable=False) # e.g. Python, PHP, JavaScript, Railway
    features = db.Column(db.Text, nullable=True) # Bullet points or JSON string
    image = db.Column(db.String(255), nullable=True, default='default_project.jpg')
    github_url = db.Column(db.String(255), nullable=True)
    demo_url = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'technologies': self.technologies,
            'category': self.category,
            'features': self.features.split('\n') if self.features else [],
            'image': self.image,
            'github_url': self.github_url,
            'demo_url': self.demo_url,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else ''
        }

    def __repr__(self):
        return f'<Project {self.title}>'

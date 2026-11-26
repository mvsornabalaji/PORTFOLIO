from models import db

class Skill(db.Model):
    __tablename__ = 'skills'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False) # Frontend, Backend, Database, Other, Railway Signalling
    percentage = db.Column(db.Integer, nullable=False, default=85)
    icon = db.Column(db.String(50), nullable=True, default='fas fa-code')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'percentage': self.percentage,
            'icon': self.icon
        }

    def __repr__(self):
        return f'<Skill {self.name} ({self.category})>'

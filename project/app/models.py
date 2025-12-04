from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class Role(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(255), nullable=True)
    
    def __repr__(self):
        return '<Role %r>' % self.name

class SystemSetting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    app_name = db.Column(db.String(255), nullable=False, default='政企智能舆情分析报告生成智能体应用系统')
    logo_url = db.Column(db.String(500), nullable=True)
    
    def __repr__(self):
        return '<SystemSetting %r>' % self.app_name

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'), nullable=False)
    
    role = db.relationship('Role', backref=db.backref('users', lazy=True))
    
    def __repr__(self):
        return '<User %r>' % self.username
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User:
    def __init__(self, name, email, password, role='student'):
        self.name = name
        self.email = email
        self.password_hash = generate_password_hash(password)
        self.role = role
        self.created_at = datetime.utcnow()
    
    def to_dict(self):
        return {
            'name': self.name,
            'email': self.email,
            'password_hash': self.password_hash,
            'role': self.role,
            'created_at': self.created_at
        }
    
    @staticmethod
    def verify_password(password_hash, password):
        return check_password_hash(password_hash, password)

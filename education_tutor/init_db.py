"""
Database initialization script
Run this to create indexes and sample data
"""

from pymongo import MongoClient
from models.user import User
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

def init_database():
    """Initialize database with indexes and sample data"""
    
    # Connect to MongoDB
    mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/education_tutor')
    client = MongoClient(mongo_uri)
    db = client.get_database()
    
    print("🔧 Initializing database...")
    
    # Create indexes
    print("Creating indexes...")
    db.users.create_index('email', unique=True)
    db.questions.create_index('user_id')
    db.questions.create_index('timestamp')
    db.materials.create_index('subject')
    
    print("✅ Indexes created")
    
    # Check if admin exists
    admin_exists = db.users.find_one({'email': 'admin@tutor.com'})
    
    if not admin_exists:
        print("Creating sample admin account...")
        admin = User('Admin User', 'admin@tutor.com', 'admin123', 'admin')
        db.users.insert_one(admin.to_dict())
        print("✅ Admin created: admin@tutor.com / admin123")
    else:
        print("ℹ️  Admin account already exists")
    
    # Add sample study materials
    materials_count = db.materials.count_documents({})
    
    if materials_count == 0:
        print("Adding sample study materials...")
        
        sample_materials = [
            {
                'title': 'Introduction to Algebra',
                'subject': 'Mathematics',
                'content': 'Algebra is a branch of mathematics dealing with symbols and rules for manipulating those symbols.',
                'type': 'note',
                'uploaded_by': 'System',
                'uploaded_at': datetime.utcnow()
            },
            {
                'title': 'Photosynthesis Basics',
                'subject': 'Science',
                'content': 'Photosynthesis is the process by which plants use sunlight, water and carbon dioxide to create oxygen and energy.',
                'type': 'note',
                'uploaded_by': 'System',
                'uploaded_at': datetime.utcnow()
            },
            {
                'title': 'English Grammar Rules',
                'subject': 'English',
                'content': 'Basic grammar rules including parts of speech, sentence structure, and punctuation.',
                'type': 'note',
                'uploaded_by': 'System',
                'uploaded_at': datetime.utcnow()
            },
            {
                'title': 'Introduction to Programming',
                'subject': 'Computer',
                'content': 'Programming is the process of creating instructions for computers to follow.',
                'type': 'note',
                'uploaded_by': 'System',
                'uploaded_at': datetime.utcnow()
            }
        ]
        
        db.materials.insert_many(sample_materials)
        print(f"✅ Added {len(sample_materials)} sample materials")
    else:
        print(f"ℹ️  Database already has {materials_count} materials")
    
    # Print statistics
    print("\n📊 Database Statistics:")
    print(f"   Users: {db.users.count_documents({})}")
    print(f"   Questions: {db.questions.count_documents({})}")
    print(f"   Materials: {db.materials.count_documents({})}")
    
    print("\n✅ Database initialization complete!")
    print("\n🎓 You can now run the application with: python app.py")
    print("\n📝 Sample Admin Login:")
    print("   Email: admin@tutor.com")
    print("   Password: admin123")
    print("\n📝 Or create custom admin with: python create_admin.py")
    
    client.close()

if __name__ == '__main__':
    try:
        init_database()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure MongoDB is running and .env file is configured correctly!")

"""
Quick script to create admin user
Run this to create an admin account
"""

from pymongo import MongoClient
from models.user import User
import os
from dotenv import load_dotenv

load_dotenv()

def create_admin():
    """Create admin user"""
    
    # Connect to MongoDB
    mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/education_tutor')
    client = MongoClient(mongo_uri)
    db = client.get_database()
    
    print("=" * 60)
    print("CREATE ADMIN ACCOUNT")
    print("=" * 60)
    
    # Admin credentials
    admin_email = "admin@tutor.com"
    admin_password = "admin123"
    admin_name = "Admin User"
    
    # Check if admin exists
    existing_admin = db.users.find_one({'email': admin_email})
    
    if existing_admin:
        print(f"\n⚠️  Admin already exists with email: {admin_email}")
        print("\nExisting Admin Credentials:")
        print(f"   Email: {admin_email}")
        print(f"   Password: admin123")
        
        # Ask if want to create new one
        create_new = input("\nCreate a new admin? (y/n): ").lower()
        
        if create_new == 'y':
            admin_email = input("Enter new admin email: ")
            admin_password = input("Enter new admin password: ")
            admin_name = input("Enter admin name: ")
        else:
            print("\n✅ Use existing admin credentials to login")
            client.close()
            return
    
    # Create admin
    try:
        admin = User(admin_name, admin_email, admin_password, 'admin')
        db.users.insert_one(admin.to_dict())
        
        print("\n" + "=" * 60)
        print("✅ ADMIN CREATED SUCCESSFULLY!")
        print("=" * 60)
        print("\n📧 Admin Login Credentials:")
        print(f"   Email:    {admin_email}")
        print(f"   Password: {admin_password}")
        print(f"   Role:     Admin")
        print("\n" + "=" * 60)
        print("\n🚀 You can now login at: http://localhost:5000/auth/login")
        print("\n")
        
    except Exception as e:
        print(f"\n❌ Error creating admin: {e}")
    
    client.close()

if __name__ == '__main__':
    try:
        create_admin()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("  1. MongoDB is running")
        print("  2. .env file is configured")
        print("  3. Dependencies are installed (pip install -r requirements.txt)")

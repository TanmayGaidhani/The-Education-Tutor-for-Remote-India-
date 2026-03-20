"""
Quick script to create student user for testing
Run this to create a student account
"""

from pymongo import MongoClient
from models.user import User
import os
from dotenv import load_dotenv

load_dotenv()

def create_student():
    """Create student user"""
    
    # Connect to MongoDB
    mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/education_tutor')
    client = MongoClient(mongo_uri)
    db = client.get_database()
    
    print("=" * 60)
    print("CREATE STUDENT ACCOUNT")
    print("=" * 60)
    
    # Student credentials
    student_email = "student@tutor.com"
    student_password = "student123"
    student_name = "Test Student"
    
    # Check if student exists
    existing_student = db.users.find_one({'email': student_email})
    
    if existing_student:
        print(f"\n⚠️  Student already exists with email: {student_email}")
        print("\nExisting Student Credentials:")
        print(f"   Email: {student_email}")
        print(f"   Password: student123")
        
        # Ask if want to create new one
        create_new = input("\nCreate a new student? (y/n): ").lower()
        
        if create_new == 'y':
            student_email = input("Enter new student email: ")
            student_password = input("Enter new student password: ")
            student_name = input("Enter student name: ")
        else:
            print("\n✅ Use existing student credentials to login")
            client.close()
            return
    
    # Create student
    try:
        student = User(student_name, student_email, student_password, 'student')
        db.users.insert_one(student.to_dict())
        
        print("\n" + "=" * 60)
        print("✅ STUDENT CREATED SUCCESSFULLY!")
        print("=" * 60)
        print("\n📧 Student Login Credentials:")
        print(f"   Email:    {student_email}")
        print(f"   Password: {student_password}")
        print(f"   Role:     Student")
        print("\n" + "=" * 60)
        print("\n🚀 You can now login at: http://localhost:5000/auth/login")
        print("\n")
        
    except Exception as e:
        print(f"\n❌ Error creating student: {e}")
    
    client.close()

if __name__ == '__main__':
    try:
        create_student()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("  1. MongoDB is running")
        print("  2. .env file is configured")
        print("  3. Dependencies are installed (pip install -r requirements.txt)")

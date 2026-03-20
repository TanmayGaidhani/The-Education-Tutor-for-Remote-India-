# 🎓 AI Tutor for Rural Education

A web platform that helps students in remote areas of India learn basic subjects using an AI tutor.

## 🌟 Features

### Student Features
- ✅ User Registration & Login
- 🤖 AI-powered tutor for instant answers
- 📚 Multiple subjects (Math, Science, English, Computer)
- 🌐 Regional language support (Hindi, Marathi, English)
- 🎤 Voice input for questions
- 📝 Question history tracking
- 💾 Offline study materials

### Admin/Teacher Features
- 📤 Upload study materials (notes, videos, PDFs)
- 👀 Monitor student questions
- 📊 Track platform usage
- 📈 View statistics

## 🛠️ Tech Stack

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Flask (Python)
- **Database**: MongoDB
- **AI**: SCALEDOWN API
- **Additional**: Speech Recognition API

## 📁 Project Structure

```
education_tutor/
│
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
│
├── templates/            # HTML templates
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── chat.html
│   └── admin.html
│
├── static/               # Static files
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── chat.js
│   └── images/
│
├── models/               # Data models
│   └── user.py
│
├── routes/               # Route handlers
│   ├── auth.py          # Authentication routes
│   ├── chat.py          # Chat/AI routes
│   └── admin.py         # Admin routes
│
└── utils/                # Utility functions
    └── ai_helper.py     # AI API integration
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MongoDB installed and running
- SCALEDOWN API key

### Step 1: Install MongoDB
Download and install MongoDB from: https://www.mongodb.com/try/download/community

Start MongoDB service:
```bash
# Windows
net start MongoDB

# Linux/Mac
sudo systemctl start mongod
```

### Step 2: Clone and Setup Project
```bash
cd education_tutor

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy example env file
copy .env.example .env

# Edit .env file and add your credentials:
# SCALEDOWN_API_KEY=your_api_key_here
# MONGO_URI=mongodb://localhost:27017/education_tutor
# SECRET_KEY=your_secret_key_here
```

### Step 4: Run the Application
```bash
python app.py
```

Visit: http://localhost:5000

## 🔑 Default Login Credentials

After running `python init_db.py`, use these credentials:

**Admin Account:**
```
Email:    admin@tutor.com
Password: admin123
```

**Create Student Account:**
- Register at: http://localhost:5000/auth/register
- Or run: `python create_student.py`

For more details, see `CREDENTIALS.md`

## 📖 Usage Guide

### For Students:
1. Register with email and password
2. Login to access dashboard
3. Click "Start Learning" to open AI tutor chat
4. Select subject and language
5. Ask questions and get instant explanations
6. Use voice input for hands-free learning

### For Teachers/Admins:
1. Register with role "Teacher/Admin"
2. Login to access admin dashboard
3. Upload study materials
4. Monitor student questions
5. Track usage statistics

## 🎯 Key Features Explained

### AI Tutor Chat
- Students can ask any question related to their subjects
- AI provides simple, easy-to-understand explanations
- Supports multiple subjects
- Context-aware responses

### Regional Language Support
- Interface available in English, Hindi, and Marathi
- AI responses can be translated (feature in development)
- Voice input supports Indian English

### Low Bandwidth Mode
- Optimized for slow internet connections
- Text-based interface
- Compressed images
- Offline study materials

### Question History
- All questions are saved
- Students can review past Q&A
- Helps track learning progress

## 🔧 Advanced Features (Coming Soon)

- ✨ Quiz Generator - AI generates quizzes automatically
- 🌍 Full translation support with Google Translate API
- 📱 Mobile app version
- 📊 Advanced analytics for teachers
- 🎥 Video lessons integration
- 📖 Interactive study materials

## 🗄️ Database Collections

### users
```json
{
  "name": "Student Name",
  "email": "student@example.com",
  "password_hash": "hashed_password",
  "role": "student",
  "created_at": "2026-03-11T00:00:00"
}
```

### questions
```json
{
  "user_id": "user_object_id",
  "user_name": "Student Name",
  "question": "What is photosynthesis?",
  "answer": "AI response...",
  "subject": "Science",
  "language": "en",
  "timestamp": "2026-03-11T00:00:00"
}
```

### materials
```json
{
  "title": "Introduction to Algebra",
  "subject": "Mathematics",
  "content": "Material content...",
  "type": "note",
  "uploaded_by": "Teacher Name",
  "uploaded_at": "2026-03-11T00:00:00"
}
```

## 🔐 Security Features

- Password hashing with werkzeug
- Session-based authentication
- Role-based access control
- Input validation and sanitization

## 🤝 Contributing

This project is designed for educational purposes. Feel free to:
- Add new features
- Improve UI/UX
- Fix bugs
- Add more subjects
- Enhance AI responses

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Developer Notes

### Testing the AI Integration
1. Make sure you have a valid SCALEDOWN API key
2. Test with simple questions first
3. Monitor API usage and rate limits

### Customizing Subjects
Edit the subject lists in:
- `templates/chat.html`
- `templates/admin.html`
- `templates/dashboard.html`

### Adding New Languages
1. Update language selector in `templates/chat.html`
2. Implement translation in `utils/ai_helper.py`
3. Add language-specific prompts

## 🐛 Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB is running
- Check MONGO_URI in .env file
- Verify MongoDB port (default: 27017)

### AI API Not Working
- Verify SCALEDOWN_API_KEY in .env
- Check API endpoint URL
- Monitor API rate limits

### Voice Input Not Working
- Use Chrome or Edge browser
- Allow microphone permissions
- Check browser console for errors

## 📞 Support

For issues or questions:
- Check the troubleshooting section
- Review error logs in console
- Verify all dependencies are installed

---

**Built with ❤️ for students in rural India**

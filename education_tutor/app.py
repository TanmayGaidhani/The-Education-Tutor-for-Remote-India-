from flask import Flask, render_template, redirect, url_for, session
from flask_pymongo import PyMongo
from config import Config
from routes.auth import auth_bp
from routes.chat import chat_bp
from routes.admin import admin_bp
from routes.study import study_bp

app = Flask(__name__)
app.config.from_object(Config)

# Initialize MongoDB
mongo = PyMongo(app)
app.mongo = mongo

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(chat_bp, url_prefix='/chat')
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(study_bp, url_prefix='/study')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return render_template('dashboard.html', user=session)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

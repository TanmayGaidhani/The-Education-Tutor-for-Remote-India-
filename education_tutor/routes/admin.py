from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app, jsonify
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('role') != 'admin':
            flash('Admin access required', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

@admin_bp.route('/')
@admin_required
def admin_dashboard():
    # Get statistics
    total_students = current_app.mongo.db.users.count_documents({'role': 'student'})
    total_questions = current_app.mongo.db.questions.count_documents({})
    
    # Recent questions
    recent_questions = list(current_app.mongo.db.questions.find().sort('timestamp', -1).limit(10))
    
    return render_template('admin.html', 
                         total_students=total_students,
                         total_questions=total_questions,
                         recent_questions=recent_questions)

@admin_bp.route('/questions')
@admin_required
def view_questions():
    questions = list(current_app.mongo.db.questions.find().sort('timestamp', -1))
    for q in questions:
        q['_id'] = str(q['_id'])
    return jsonify({'success': True, 'questions': questions})

@admin_bp.route('/upload-material', methods=['POST'])
@admin_required
def upload_material():
    title = request.form.get('title')
    subject = request.form.get('subject')
    content = request.form.get('content')
    material_type = request.form.get('type', 'note')
    
    material = {
        'title': title,
        'subject': subject,
        'content': content,
        'type': material_type,
        'uploaded_by': session['name'],
        'uploaded_at': datetime.utcnow()
    }
    
    current_app.mongo.db.materials.insert_one(material)
    flash('Material uploaded successfully', 'success')
    return redirect(url_for('admin.admin_dashboard'))

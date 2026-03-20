from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for, current_app
from utils.ai_helper import ask_ai, translate_text
from datetime import datetime

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/')
def chat_page():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return render_template('chat.html')

@chat_bp.route('/ask', methods=['POST'])
def ask():
    if 'user_id' not in session:
        return jsonify({'success': False, 'reply': 'Please login first'}), 401
    
    data = request.json
    question = data.get('question')
    subject = data.get('subject', 'General')
    language = data.get('language', 'en')
    
    if not question:
        return jsonify({'success': False, 'reply': 'Question is required'})
    
    # Get recent conversation history for context (last 3 Q&A)
    conversation_history = list(current_app.mongo.db.questions.find(
        {'user_id': session['user_id']}
    ).sort('timestamp', -1).limit(3))
    
    # Reverse to get chronological order
    conversation_history.reverse()
    
    # Get AI response with conversation context
    ai_response = ask_ai(question, subject, conversation_history)
    
    # Save to database
    question_doc = {
        'user_id': session['user_id'],
        'user_name': session['name'],
        'question': question,
        'answer': ai_response.get('reply', ''),
        'subject': subject,
        'language': language,
        'timestamp': datetime.utcnow()
    }
    current_app.mongo.db.questions.insert_one(question_doc)
    
    # Translate if needed
    if language != 'en' and ai_response.get('success'):
        translation = translate_text(ai_response['reply'], language)
        ai_response['translation'] = translation
    
    return jsonify(ai_response)

@chat_bp.route('/history')
def history():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    questions = list(current_app.mongo.db.questions.find(
        {'user_id': session['user_id']}
    ).sort('timestamp', -1).limit(50))
    
    # Convert ObjectId to string
    for q in questions:
        q['_id'] = str(q['_id'])
    
    return jsonify({'success': True, 'questions': questions})

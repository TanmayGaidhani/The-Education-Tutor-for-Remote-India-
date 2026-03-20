from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for, current_app
from utils.ai_helper import ask_ai
from datetime import datetime

study_bp = Blueprint('study', __name__)

STUDY_MATERIALS = {
    'Mathematics': [
        {'title': 'Number System', 'description': 'Natural, whole, integers, rational numbers', 'icon': '🔢'},
        {'title': 'Algebra Basics', 'description': 'Variables, expressions, equations', 'icon': '📐'},
        {'title': 'Geometry', 'description': 'Shapes, angles, area and perimeter', 'icon': '📏'},
        {'title': 'Fractions & Decimals', 'description': 'Operations with fractions and decimals', 'icon': '➗'},
    ],
    'Science': [
        {'title': 'Plants & Animals', 'description': 'Living organisms and their features', 'icon': '🌱'},
        {'title': 'Human Body', 'description': 'Organs and their functions', 'icon': '🫀'},
        {'title': 'Force & Motion', 'description': 'Push, pull, speed and movement', 'icon': '⚡'},
        {'title': 'Water Cycle', 'description': 'Evaporation, condensation, rainfall', 'icon': '💧'},
    ],
    'English': [
        {'title': 'Grammar Basics', 'description': 'Nouns, verbs, adjectives', 'icon': '📝'},
        {'title': 'Reading Comprehension', 'description': 'Understanding passages', 'icon': '📖'},
        {'title': 'Writing Skills', 'description': 'Essays, letters, stories', 'icon': '✍️'},
        {'title': 'Vocabulary', 'description': 'Common words and meanings', 'icon': '🔤'},
    ],
    'Computer': [
        {'title': 'Computer Basics', 'description': 'Hardware, software, input/output', 'icon': '💻'},
        {'title': 'Internet & Email', 'description': 'Browsing, sending emails safely', 'icon': '🌐'},
        {'title': 'MS Office', 'description': 'Word, Excel, PowerPoint basics', 'icon': '📊'},
        {'title': 'Programming Intro', 'description': 'What is coding and how it works', 'icon': '👨‍💻'},
    ],
}

@study_bp.route('/')
def materials():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return render_template('study.html', materials=STUDY_MATERIALS)

@study_bp.route('/topic', methods=['POST'])
def get_topic_content():
    if 'user_id' not in session:
        return jsonify({'success': False}), 401
    data = request.json
    topic = data.get('topic')
    subject = data.get('subject')
    prompt = f"Explain '{topic}' from {subject} in simple language for a rural Indian student. Give key points and one real-life example."
    result = ask_ai(prompt, subject)
    return jsonify(result)


@study_bp.route('/quiz')
def quiz_page():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return render_template('quiz.html')

@study_bp.route('/quiz/generate', methods=['POST'])
def generate_quiz():
    if 'user_id' not in session:
        return jsonify({'success': False}), 401
    data = request.json
    subject = data.get('subject', 'General')
    difficulty = data.get('difficulty', 'easy')
    prompt = f"""Generate 5 multiple choice questions on {subject} for a {difficulty} level rural Indian student.
Return ONLY a JSON array in this exact format, no extra text:
[
  {{
    "question": "question text",
    "options": ["A) option1", "B) option2", "C) option3", "D) option4"],
    "answer": "A) option1",
    "explanation": "brief explanation"
  }}
]"""
    result = ask_ai(prompt, subject)
    if result.get('success'):
        import json, re
        try:
            text = result['reply']
            match = re.search(r'\[.*\]', text, re.DOTALL)
            if match:
                questions = json.loads(match.group())
                return jsonify({'success': True, 'questions': questions})
        except Exception:
            pass
    return jsonify({'success': False, 'reply': 'Could not generate quiz. Try again.'})


@study_bp.route('/progress')
def progress_page():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    questions = list(current_app.mongo.db.questions.find(
        {'user_id': session['user_id']}
    ).sort('timestamp', -1).limit(50))
    for q in questions:
        q['_id'] = str(q['_id'])
        if isinstance(q.get('timestamp'), datetime):
            q['timestamp'] = q['timestamp'].strftime('%d %b %Y, %I:%M %p')
    subject_counts = {}
    for q in questions:
        s = q.get('subject', 'General')
        subject_counts[s] = subject_counts.get(s, 0) + 1
    return render_template('progress.html', questions=questions, subject_counts=subject_counts)

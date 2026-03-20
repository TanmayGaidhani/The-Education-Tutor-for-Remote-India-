from groq import Groq
from config import Config


def ask_ai(question, subject=None, conversation_history=None):
    api_key = Config.GROQ_API_KEY

    if not api_key:
        return {'success': False, 'reply': 'AI API key not configured. Please add GROQ_API_KEY to .env file'}

    system_prompt = """You are a helpful tutor for students in rural India.
Explain concepts in very simple language using everyday examples.
Keep answers short and clear (2-3 paragraphs maximum)."""

    if subject and subject != 'General':
        system_prompt += f" The subject is {subject}."

    messages = [{"role": "system", "content": system_prompt}]

    if conversation_history:
        for item in conversation_history[-3:]:
            messages.append({"role": "user", "content": item.get('question', '')})
            messages.append({"role": "assistant", "content": item.get('answer', '')})

    messages.append({"role": "user", "content": question})

    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=500,
            temperature=0.7
        )
        return {'success': True, 'reply': response.choices[0].message.content}
    except Exception as e:
        return {'success': False, 'reply': f'An error occurred: {str(e)}'}


def translate_text(text, target_language='hi'):
    language_map = {'hi': 'Hindi', 'mr': 'Marathi', 'en': 'English'}
    return {
        'success': True,
        'translated_text': text,
        'target_language': language_map.get(target_language, 'English'),
        'note': 'Translation feature coming soon'
    }

from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'avengers_assemble_secret'

# Data Structure
QUESTIONS = [
    {
        "id": 1,
        "question": "What is the name of Thor's original hammer?",
        "options": ["Mjolnir", "Stormbreaker", "Gungnir", "Jarnbjorn"],
        "answer": "Mjolnir"
    },
    {
        "id": 2,
        "question": "What year was the first Iron Man movie released?",
        "options": ["2005", "2007", "2008", "2010"],
        "answer": "2008"
    },
    {
        "id": 3,
        "question": "Who was able to pick up Thor’s hammer in Avengers: Age of Ultron?",
        "options": ["Tony Stark", "Steve Rogers", "Vision", "Bruce Banner"],
        "answer": "Vision"
    }
]

@app.route('/')
def index():
    session.clear()
    return render_template('index.html')

@app.route('/quiz/<int:q_id>', methods=['GET', 'POST'])
def quiz(q_id):
    if q_id == 0:
        session['score'] = 0
        return redirect(url_for('quiz', q_id=1))

    if request.method == 'POST':
        user_answer = request.form.get('answer')
        correct_answer = QUESTIONS[q_id-1]['answer']
        
        if user_answer == correct_answer:
            session['score'] = session.get('score', 0) + 1
        
        if q_id < len(QUESTIONS):
            return redirect(url_for('quiz', q_id=q_id + 1))
        else:
            return redirect(url_for('results'))

    question = QUESTIONS[q_id-1]
    progress = (q_id / len(QUESTIONS)) * 100
    return render_template('quiz.html', question=question, progress=progress)

@app.route('/results')
def results():
    score = session.get('score', 0)
    total = len(QUESTIONS)
    percentage = (score / total) * 100
    
    if percentage >= 80:
        rank = "Avenger Level"
    elif percentage >= 50:
        rank = "S.H.I.E.L.D. Agent"
    else:
        rank = "Civilian"
        
    return render_template('quiz.html', results=True, score=score, total=total, rank=rank)

if __name__ == '__main__':
    app.run(debug=True)
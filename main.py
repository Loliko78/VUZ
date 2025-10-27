import g4f
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    answer = ""
    
    if request.method == 'POST':
        prompt = request.form.get('prompt')
        
        if prompt:
            try:
                response = g4f.ChatCompletion.create(
                    model=g4f.models.evil,
                    messages=[{"role": "user", "content": prompt}],
                )
                answer = response
            except Exception as e:
                answer = f"Произошла ошибка при обработке запроса: {str(e)}"
    
    return render_template('index.html', answer=answer)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=10000)
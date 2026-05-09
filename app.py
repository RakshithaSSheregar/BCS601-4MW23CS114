from flask import Flask, render_template, request

app = Flask(__name__)

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

@app.route('/', methods=['GET', 'POST'])
def home():
    results = []

    if request.method == 'POST':
        start = int(request.form['start'])
        end = int(request.form['end'])

        for num in range(start, end + 1):
            results.append((num, factorial(num)))

    return render_template('index.html', results=results)

if __name__ == '__main__':
    app.run(debug=True)

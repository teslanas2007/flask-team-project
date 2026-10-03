from flask import Flask, render_template

app = Flask(__name__)

@app.route('/test')
def test():
    return "Тестова сторінка"
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)

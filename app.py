#головний модуль сервера
from flask import Flask, render_template

app = Flask(__name__)

#головна сторінка
@app.route('/')
def index():
    return render_template('index.html')


# Маршрут реєстрації

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/login')
def login():
    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask
from flask import request
from flask import render_template
from flask import session
from flask import url_for

app = Flask(__name__)



@app.route('/')
def main():
    word = "It Works!"
    return render_template('main.html',word=word)


@app.route('/login', methods=['POST'])
def login():
    username = request.form['name']
    password = request.form['password']
    return render_template('login.html',username=username,password=password)























if __name__ == '__main__':
    app.run(debug=True)

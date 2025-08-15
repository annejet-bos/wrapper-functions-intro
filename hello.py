from flask import Flask
app = Flask(__name__)

def make_bold(function):
    def wrapper():
        return f"<b> {function()} </b>"
    return wrapper


def make_emphasis(function):
    def wrapper():
        return f"<em> {function()} </em>"
    return wrapper

def make_underlined(function):
    def wrapper():
        return f"<u> {function()} </u>"
    return wrapper


@app.route('/') #als de user in deze path zit -> in dit geval de homepagina -> call dan deze functie en laat hello world zien
def hello_world():
    return ('<h1 style="text-align: center">Hello, World!</h1>'
            '<p>This is a paragraph.</p>'
            '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExeThrZnN0eW9ucDk2ZjE2eWlqZXllNjg5N3hnZjNvbGVrcWF0emFzayZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3oriO0OEd9QIDdllqo/giphy.gif" width=200>')

@app.route('/bye')
@make_bold
@make_emphasis
@make_underlined
def say_bye():
    return "Bye"


@app.route('/username/<name>/<int:number>')
def greet(name, number):
    return f"Hello there {name}, you are {number} years old!"


if __name__ == "__main__":
    #run the code within the current file -> running hello.py
    app.run(debug = True)

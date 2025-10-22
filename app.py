#Task: Building a Portfolio Website using Flask
from flask import Flask, render_template, request, redirect
app = Flask(__name__)

#Home route or index page
@app.route('/')
def index():
    return render_template('index.html')

#Contact route
@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    with open("contacts.txt", "a") as file:
        file.write(f"Name:{name}, Email: {email}, Message: {message}\n")
    return redirect('/')

if __name__ == '__main__':
    app.run(debug = True)
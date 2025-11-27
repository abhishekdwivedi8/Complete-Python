# Warning --> Don't put any confidential files in static folder
# One use case of Jinja Template is to pass a variable to a template 
from flask import Flask,render_template# Flask is a class 

app = Flask(__name__)# This creates a new flask app

@app.route("/")# This tells when any people go to / then this entire content will be loaded
def hello_world():
     marks={
        "Radha Rani Pyari":100,
        "Krishn Pyare":100,
        "Sita Maiya Pyari":100,
        "Ram Ji Pyare":100,
        "Lakshman Ji Pyare":100
    }
     return render_template("index.html",marks=marks)     
    

app.run(debug=True)
# Warning --> Don't put any confidential files in static folder
#All the content to be visible and accessible to user should be only placed at static folder
from flask import Flask,render_template# Flask is a class 

app = Flask(__name__)# This creates a new flask app

@app.route("/")# This tells when any people go to / then this entire content will be loaded
def hello_world():
    return render_template("index.html")

app.run(port=8000,debug=True)
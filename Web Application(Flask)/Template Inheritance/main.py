# Warning --> Don't put any confidential files in static folder
#All the content to be visible and accessible to user should be only placed at static folder
from flask import Flask,render_template# Flask is a class 

app = Flask(__name__)# This creates a new flask app

@app.route("/")# This tells when any people go to / then this entire content will be loaded
def home():
    return render_template("index.html")

@app.route("/about")# This tells when any people go to / then this entire content will be loaded
def about():
    return render_template("about.html")

@app.route("/contact")# This tells when any people go to / then this entire content will be loaded
def contact():
    return render_template("contact.html")

app.run(debug=True)
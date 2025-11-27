# Warning --> Don't put any confidential files in static folder
from flask import Flask,render_template# Flask is a class 

app = Flask(__name__)# This creates a new flask app

@app.route("/")# This tells when any people go to / then this entire content will be loaded
def home():
    return render_template("home.html")

@app.route("/services")# This tells when any people go to / then this entire content will be loaded
def services():
    return render_template("services.html")


@app.route("/contact")# This tells when any people go to / then this entire content will be loaded
def contact():
    return render_template("contact.html")


@app.route("/about")# This tells when any people go to / then this entire content will be loaded
def about():
    return render_template("about.html")


app.run(debug=True)
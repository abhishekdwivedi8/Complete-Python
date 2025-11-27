# Warning --> Don't put any confidential files in static folder
#All the content to be visible and accessible to user should be only placed at static folder
from flask import Flask,render_template,jsonify# Flask is a class 

app = Flask(__name__)# This creates a new flask app

@app.route("/")# This tells when any people go to / then this entire content will be loaded
def json():
    marks={
    "Radha":100,
    "Krishn":100,
    "Sita":100,
    "Ram":100,
    "Lakshman":100,
    "Hanuman":100,
    "Abhishek":80
    }
    values=[1,marks,81]
    return jsonify(values)

app.run(debug=True)
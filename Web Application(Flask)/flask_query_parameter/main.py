# Warning --> Don't put any confidential files in static folder
#All the content to be visible and accessible to user should be only placed at static folder
from flask import Flask,render_template# Flask is a class 
from flask import request

app = Flask(__name__)# This creates a new flask app

@app.route("/")# This tells when any people go to / then this entire content will be loaded
def hello_world():
    name="Kanahiya"
    token=100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000

    if "name" in request.args.keys():
        name=request.args['name']
    if "token" in request.args.keys():
        token=request.args['token']

    return render_template("index.html", name=name,token=token)

app.run(debug=True)
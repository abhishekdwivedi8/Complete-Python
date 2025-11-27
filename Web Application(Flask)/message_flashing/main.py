# Warning --> Don't put any confidential files in static folder
#All the content to be visible and accessible to user should be only placed at static folder
from flask import Flask,render_template,flash,redirect# Flask is a class 

app = Flask(__name__)# This creates a new flask app
app.secret_key="RadheRadheKanha8t34tbdvwhdmnd"
@app.route("/")# This tells when any people go to / then this entire content will be loaded
def hello_world():
    return render_template("index.html")

@app.route("/logout")# This tells when any people go to / then this entire content will be loaded
def logout():
    flash("You have been logged out!","success")
    return render_template("logout.html")

app.run(debug=True)
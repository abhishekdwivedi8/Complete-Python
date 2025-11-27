# Warning --> Don't put any confidential files in static folder
#All the content to be visible and accessible to user should be only placed at static folder
from flask import Flask,render_template# Flask is a class 
# app=Flask(__name__,static_url_path="/static")# This creates a new flask app
app = Flask(__name__,static_folder="assets",static_url_path="/public")# This is how you change static folder location path in static_folder 
#we do not need to put / since in static_url_path we need to put /
@app.route("/")# This tells when any people go to / then this entire content will be loaded
def hello_world():
    return render_template("index.html")
app.run(debug=True)
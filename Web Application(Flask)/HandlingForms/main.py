# Warning --> Don't put any confidential files in static folder
# Get Method -> In get request method user request for some data from srevre
# Post Method -> In post method user sends data to server
from flask import Flask,render_template,request# Flask is a class 

app = Flask(__name__)# This creates a new flask app

@app.route("/",methods=["GET","POST"])# This tells when any people go to / then this entire content will be loaded
def hello_world():
    if(request.method=="POST"):
        #Handle the form
        with open("file.txt","w") as f:
            f.write(f"The  name is {request.form['name']} and email is {request.form['email']}")
        return render_template("index.html")
    else:
        return render_template("index.html")

app.run(debug=True)
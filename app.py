from flask import Flask

app = Flask(__name__)

#This will conenct the frontend to the backend so data can be
#Fetched or changed from/to the database

@app.route("/api/test")
def hello():
    return "n/a"
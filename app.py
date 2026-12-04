from flask import Flask
from database import *

app = Flask(__name__)

#This will conenct the frontend to the backend so data can be
#Fetched or changed from/to the database

@app.route("/api/create/events")
def create_events(event, club, location, date, start, end):
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return data

@app.route("/api/add/members")
def add_members(id, club):
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return data

@app.route("/api/update/officers")
def add_officer(id, position, club):
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return data

@app.route("/api/create/club")
def create_club(club, categories, description):
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return data

@app.route("/api/process/events")
def process_event(event, club):
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return data

@app.route("/api/search/events")
def search_events(event, club):
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return data

@app.route("/api/search/clubs")
def search_clubs(event, club, location, date, start, end):
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return data
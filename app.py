from flask import Flask
from database import *

app = Flask(__name__)

#This will conenct the frontend to the backend so data can be
#Fetched or changed from/to the database

@app.route("/api/create/events", methods=["POST"])
def create_events(input):
    input = request.get_json()
    event = input['event']
    club = input['club']
    location = input['location']
    date = input['date']
    start = input['start']
    end = input['end']
    if event and club and location and date and start and end:
        data = post_event(event, club, location, date, start, end)
    else:
        return "No", 400
    return [{
        "event_name": row[0],
        "club_name": row[1],
        "location": row[2],
        "date": row[3],
        "start": row[4],
        "end": row[5]
    } for row in data]

@app.route("/api/add/members", methods=["POST"])
def add_members(input):
    id = input['id']
    club = input['club']
    if id and club:
        data = post_members(id, club)
    else:
        return "No", 400
    return [{
        "id": row[0],
        "member_type": row[1],
        "club_affiliation": row[2]
    } for row in data]

@app.route("/api/update/officers", methods=["GET", "PUT"])
def add_officer(input):
    id = input['id']
    position = input['position']
    club = input['club']
    if id and position and club:
        data = put_officers(id, position, club)
    else:
        return "No", 400
    return [{
        "id": row[0],
        "member_type": row[1],
        "club_affiliation": row[2]
    } for row in data]

@app.route("/api/create/club", methods=["POST"])
def create_club(input):
    categories = input['categories']
    club = input['club']
    description = input['description']
    if club and categories and description:
        data = post_club(club, categories, description)
    else:
        return "No", 400
    return [{
        "club_name": row[0],
        "club_type": row[1],
        "club_desc": row[2]
    } for row in data]

@app.route("/api/process/events", methods=["GET"])
def process_event(input):
    event = input['event']
    club = input['club']
    if event and club:
        data = get_event_info(event, club)
    else:
        return "No", 400
    return [{
        "event_name": row[0],
        "club_name": row[1],
        "location": row[2],
        "date": row[3],
        "start": row[4],
        "end": row[5]
    } for row in data]

@app.route("/api/search/events", methods=["GET"])
def search_events(input):
    event = input['event']
    club = input['club']
    if event and club:
        data = get_events(event, club)
    else:
        return "No", 400
    return [{
        "event_name": row[0],
        "club_name": row[1],
        "location": row[2],
        "date": row[3],
        "start": row[4],
        "end": row[5]
    } for row in data]

@app.route("/api/search/clubs", methods=["GET"])
def search_clubs(input):
    club = input['club']
    categories = input['categories']
    if club and categories:
        data = get_clubs(club, categories)
    else:
        return "Incomplete input", 400
    return [{
        "club_name": row[0],
        "club_type": row[1],
        "club_desc": row[2]
    }
    for row in data]

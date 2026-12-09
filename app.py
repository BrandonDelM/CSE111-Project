from flask import Flask, request
from database import *

app = Flask(__name__)


import os
from flask import Flask, request, send_from_directory
from database import *

# Folder this file is in, so the app works no matter where it is started from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)


# Flask serves the web page itself, so the page and the API share one
# address (http://127.0.0.1:5000) and no CORS setup is needed
@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "main.html")


@app.route("/<filename>")
def frontend_files(filename):
    if filename not in ("app.js", "api.js", "main.css"):
        return "Not found", 404
    return send_from_directory(BASE_DIR, filename)

@app.route("/api/create/events", methods=["POST"])
def create_events():
    input = request.get_json()
    event = input.get("event")
    club = input.get("club")
    location = input.get("location")
    date = input.get("date")
    start = input.get("start")
    end = input.get("end")
    if not (event and club and location and date and start and end):
        return "Incomplete input", 400
    data = post_event(event, club, location, date, start, end)
    if data[1] == 400:
        return "Error during query", 400
    return [{
        "event_name": row[0],
        "club_name": row[1],
        "location": row[2],
        "date": row[3],
        "start": row[4],
        "end": row[5]
    } for row in data[0]]


@app.route("/api/add/members", methods=["POST"])
def add_members():
    input = request.get_json()
    member_id = input.get("id")
    club = input.get("club")
    if not (member_id and club):
        return "Incomplete input", 400
    data = post_members(member_id, club)
    if data[1] == 400:
        return "Error during query", 400
    return [{
        "id": row[0],
        "member_type": row[1],
        "club_affiliation": row[2]
    } for row in data[0]]


@app.route("/api/update/officers", methods=["POST"])
def add_officer():
    input = request.get_json()
    member_id = input.get("id")
    position = input.get("position")
    club = input.get("club")
    if not (member_id and position and club):
        return "Incomplete input", 400
    data = put_officers(member_id, position, club)
    if data[1] == 400:
        return "Error during query", 400
    return [{
        "id": row[0],
        "member_type": row[1],
        "club_affiliation": row[2]
    } for row in data[0]]


@app.route("/api/create/club", methods=["POST"])
def create_club():
    input = request.get_json()
    club = input.get("club")
    categories = input.get("categories")
    description = input.get("description")
    if not (club and categories and description):
        return "Incomplete input", 400
    data = post_club(club, categories, description)
    if data[1] == 400:
        return "Error during query", 400
    return [{
        "club_name": row[0],
        "club_type": row[1],
        "club_desc": row[2]
    } for row in data[0]]


@app.route("/api/process/events", methods=["POST"])
def process_event():
    input = request.get_json()
    event = input.get("event")
    club = input.get("club")
    if not (event and club):
        return "Incomplete input", 400
    data = get_event_info(event, club)
    if data[1] == 400:
        return "Error during query", 400
    return [{
        "event_name": row[0],
        "club_name": row[1],
        "location": row[2],
        "date": row[3],
        "start": row[4],
        "end": row[5]
    } for row in data[0]]


@app.route("/api/search/events", methods=["POST"])
def search_events():
    input = request.get_json()
    event = input.get("event") or ""
    club = input.get("club") or ""
    date = input.get("date") or ""
    # At least one search field is needed
    if not (event or club or date):
        return "Incomplete input", 400
    data = get_events(event, club, date)
    if data[1] == 400:
        return "Error during query", 400
    return [{
        "event_name": row[0],
        "club_name": row[1],
        "location": row[2],
        "date": row[3],
        "start": row[4],
        "end": row[5]
    } for row in data[0]]


@app.route("/api/search/clubs", methods=["POST"])
def search_clubs():
    input = request.get_json()
    club = input.get("club") or ""
    categories = input.get("categories") or []
    if not isinstance(categories, list):
        return "Categories must be a list", 400
    # At least a name or one category is needed
    if not (club or categories):
        return "Incomplete input", 400
    data = get_clubs(club, categories)
    if data[1] == 400:
        return "Error during query", 400
    return [{
        "club_name": row[0],
        "club_type": row[1],
        "club_desc": row[2]
    } for row in data[0]]


@app.route("/api/categories", methods=["GET"])
def list_categories():
    data = get_categories()
    if data[1] == 400:
        return "Error during query", 400
    return data[0]


if __name__ == "__main__":
    print("Open http://127.0.0.1:5000 in your browser")
    app.run(port=5000)

    
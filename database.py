import sqlite3
from sqlite3 import Connection

def post_event(event, club, location, date, start, end):
    conn = sqlite3.connect("database.sqlite3")
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO Event 
                    (event_name, club_name, location, date, start_time, end_time)
                    VALUES (?,?,?,?,?,?)""",
                    (event, club, location, date, start, end))
    conn.commit()
    conn.close()

def post_members(id, club):
    conn = sqlite3.connect("database.sqlite3")
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO memberOf 
                    (id, member, club_affiliation)
                    VALUES (?,?,?)""",
                    (id, 'Member', club))
    conn.commit()
    conn.close()

def put_officers(id, position, club):
    conn = sqlite3.connect("database.sqlite3")
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO memberOf 
                    (id, member, club_affiliation)
                    VALUES (?,?,?)""",
                    (id, position, club))
    conn.commit()
    conn.close()

def post_club(club, categories, description):
    conn = sqlite3.connect("database.sqlite3")
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO Club 
                    (club_name, club_type, club_desc)
                    VALUES (?,?,?)""",
                    (club, categories, description))
    conn.commit()
    conn.close()

def get_event_info(event, club):
    conn = sqlite3.connect("database.sqlite3")
    cursor = conn.cursor()
    cursor.execute("""SELECT * FROM Event
                        WHERE event_name = ?
                        AND club_name = ?
                    """, (event,club))
    conn.commit()
    conn.close()

def get_events(event, club):
    conn = sqlite3.connect("database.sqlite3")
    cursor = conn.cursor()
    cursor.execute("""SELECT * FROM Event
                        WHERE event_name = ?
                        AND club_name = ?
                    """, (event,club))
    conn.commit()
    conn.close()

def get_clubs(club, categories):
    pass
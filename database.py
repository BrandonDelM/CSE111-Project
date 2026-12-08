import os
import sqlite3
from sqlite3 import Connection

# Always use the database file next to this script, even if the app started from a different folder
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.sqlite3")

def post_event(event, club, location, date, start, end):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO Event 
                        (event_name, club_name, location, date, start_time, end_time)
                        VALUES (?,?,?,?,?,?)""",
                        (event, club, location, date, start, end))
        conn.commit()
        cursor.execute("select event_name, club_name, location, date, start_time, end_time from Event")
        data = cursor.fetchall()
        conn.close()
        return data, 200
    except Exception as e:
        print(f"Error while running: {e}")
        return f"Error: {e}", 400

def post_members(id, club):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO memberOf 
                        (id, member_type, club_affiliation)
                        VALUES (?,?,?)""",
                        (id, 'Member', club))
        conn.commit()
        cursor.execute("select * from memberOf")
        data = cursor.fetchall()
        conn.close()
        return data, 200
    except Exception as e:
        print(f"Error while running: {e}")
        return f"Error: {e}", 400

def put_officers(id, position, club):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO memberOf 
                        (id, member_type, club_affiliation)
                        VALUES (?,?,?)""",
                        (id, position, club))
        conn.commit()
        cursor.execute("select * from memberOf")
        data = cursor.fetchall()
        conn.close()
        return data, 200
    except Exception as e:
        print(f"Error while running: {e}")
        return f"Error: {e}", 400

def post_club(club, categories, description):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO Club 
                        (club_name, club_type, club_desc)
                        VALUES (?,?,?)""",
                        (club, categories, description))
        conn.commit()
        cursor.execute("select club_name, club_type, club_desc from club")
        data = cursor.fetchall()
        conn.close()
        return data, 200
    except Exception as e:
        print(f"Error while running: {e}")
        return f"Error: {e}", 400

def get_event_info(event, club):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""SELECT event_name, club_name, location, date, start_time, end_time
                            FROM Event
                            WHERE event_name = ?
                            AND club_name = ?
                        """, (event,club))
        data = cursor.fetchall()
        conn.commit()
        conn.close()
        return data, 200
    except Exception as e:
        print(f"Error while running: {e}")
        return f"Error: {e}", 400

def get_events(event, club):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""SELECT event_name, club_name, location, date, start_time, end_time
                        FROM Event
                        WHERE event_name like ?
                        AND club_name like ?
                        """, (f"{event}%",f"{club}%"))
        data = cursor.fetchall()
        conn.commit()
        conn.close()
        return data, 200
    except Exception as e:
        print(f"Error while running: {e}")
        return f"Error: {e}", 400

def get_clubs(club, categories):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""SELECT club_name, club_type, club_desc FROM Club
                            WHERE club_name = ?
                            AND club_type = ?
                        """, (club, categories))
        data = cursor.fetchall()
        conn.commit()
        conn.close()
        return data, 200
    except Exception as e:
        print(f"Error while running: {e}")
        return f"Error: {e}", 400
import sqlite3
from flask import Flask, render_template, jsonify

## Initialize Flask app
app = Flask(__name__)
DATABASE = "packets.db"

## Function to get the latest packets from the database
## limit = number of packets to return, default is 10
def get_latest_packets(limit=10):
    ## Connect to the SQLite database
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row  # This allows us to access columns by name


    rows = db.execute("SELECT * FROM packets ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    ### Get the total number of rows in the packets table
    total_rows = db.execute("SELECT COUNT(*) FROM packets").fetchone()[0]
    ## Close the database connection
    db.close()
    ## Return the packets as a list of dictionaries and the total number of rows 
    return [dict(row) for row in rows], total_rows

### Flask routes
@app.route('/')
# Define the index route to render the main page
def index():
    return render_template('index.html')

# Define the API route to fetch packets in JSON format
@app.route('/api/packets')
def api_packets():
    packets, total_rows = get_latest_packets()
    return jsonify(count=total_rows, packets=packets)
# Run the Flask app with debug mode enabled to see error messages if this script is executed directly
if __name__ == '__main__':
    app.run(debug=True)
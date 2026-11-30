import sqlite3

from scapy.all import sniff

captures = ""
db = sqlite3.connect("packets.db")
db.execute("""
CREATE TABLE IF NOT EXISTS packets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    id TEXT,
    src TEXT,
    dst TEXT,
    proto TEXT,
    sport INTEGER,
    dport INTEGER
    size INTEGER
)
""")
db.commit()

# Scapy will call this once per packet
def handle_packet(pkt):
    global captures
    captures += f"<tr><td>{pkt.summary()}</td></tr>\n"


def update_html():
    global captures
    with open("index.html", "r") as f:
        html_content = f.read()

    # Replace the placeholder with the captured packets
    html_content = html_content.replace("{{ captures }}", captures)

    with open("index.html", "w") as f:
        f.write(html_content)

# prn = which function to run on each packet
sniff(count=10, prn=handle_packet)
update_html()

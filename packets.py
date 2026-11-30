import sqlite3

from scapy.all import sniff

# create a SQLite database to store packet information

db = sqlite3.connect("packets.db")
db.execute("""
CREATE TABLE IF NOT EXISTS packets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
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
    # Extract packet information
    pkt_id = str(pkt.summary())
    if not pkt.haslayer(IP):
        return  # Skip packets that do not have an IP layer
    # Extract source and destination IP addresses, protocol, and ports if available
    if pkt.haslayer(1):
        src = pkt[0][1].src
        dst = pkt[0][1].dst
        proto = pkt[0][1].name
        size = len(pkt)
        if hasattr(pkt[0][1], 'sport'):
            sport = pkt[0][1].sport
        else:
            sport = None
        if hasattr(pkt[0][1], 'dport'):
            dport = pkt[0][1].dport
        else:
            dport = None
    else:
        src = dst = proto = sport = dport = None
        size = len(pkt)
    # Insert packet information into the database
    #use plaaceholders to prevent SQL injection
    db.execute("INSERT INTO packets (id, src, dst, proto, sport, dport, size) VALUES (?, ?, ?, ?, ?, ?, ?)",
               (pkt_id, src, dst, proto, sport, dport, size))
    db.commit()

# prn = which function to run on each packet
sniff(prn=handle_packet, store=0)  # Set store=0 to avoid storing packets in memory

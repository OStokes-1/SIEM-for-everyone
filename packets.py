import sqlite3

from scapy.all import sniff, IP, TCP, UDP, ICMP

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
    dport INTEGER,
    size INTEGER
)
""")
db.commit()

# Scapy will call this once per packet
def handle_packet(pkt):
    # Extract packet information
    if not pkt.haslayer(IP):
        return  # Ignore non-IP packets
    src_ip = pkt[IP].src
    dst_ip = pkt[IP].dst
    size = len(pkt)
    if pkt.haslayer(TCP):
        proto = "TCP"
        sport = pkt[TCP].sport
        dport = pkt[TCP].dport
    elif pkt.haslayer(UDP):
        proto = "UDP"
        sport = pkt[UDP].sport
        dport = pkt[UDP].dport
    elif pkt.haslayer(ICMP):
        proto = "ICMP"
        sport = None
        dport = None
    else:
        proto = "Other"
        sport = None
        dport = None
    # Insert packet information into the database
    #use placeholders to prevent SQL injection
    db.execute("INSERT INTO packets ( src, dst, proto, sport, dport, size) VALUES (?, ?, ?, ?, ?, ?)",
               (src_ip, dst_ip, proto, sport, dport, size))
    db.commit()

# prn = which function to run on each packet
sniff(prn=handle_packet, store=0)  # Set store=0 to avoid storing packets in memory

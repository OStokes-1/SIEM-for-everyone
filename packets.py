from scapy.all import sniff

captures = ""
# Scapy will call this once per packet
def handle_packet(pkt):
    global captures
    captures += pkt.summary() + "\n"

# prn = which function to run on each packet
sniff(count=10, prn=handle_packet)
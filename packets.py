from scapy.all import sniff

# Scapy will call this once per packet
def handle_packet(pkt):
    print(pkt.summary())

# prn = which function to run on each packet
sniff(count=10, prn=handle_packet)
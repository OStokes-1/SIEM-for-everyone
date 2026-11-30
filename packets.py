from scapy.all import sniff

sniff( count=5, prn=lambda pkt: print(pkt.summary()) )

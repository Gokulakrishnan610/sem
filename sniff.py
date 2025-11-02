from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP

def show_packet(packet):
    if IP in packet:
        src = packet[IP].src
        dst = packet[IP].dst

        # TCP
        if TCP in packet:
            sport = packet[TCP].sport
            dport = packet[TCP].dport
            print(f"TCP  {src}:{sport}  ->  {dst}:{dport}")

        # UDP
        elif UDP in packet:
            sport = packet[UDP].sport
            dport = packet[UDP].dport
            print(f"UDP  {src}:{sport}  ->  {dst}:{dport}")

        # ICMP
        elif ICMP in packet:
            icmp_type = packet[ICMP].type
            icmp_code = packet[ICMP].code
            print(f"ICMP {src} -> {dst}  (type={icmp_type}, code={icmp_code})")

# Capture all IP packets (press Ctrl + C to stop)
sniff(filter="ip", prn=show_packet)
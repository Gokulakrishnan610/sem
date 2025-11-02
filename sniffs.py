import socket
import struct

# IP protocol numbers
PROTO_ICMP = 1
PROTO_TCP = 6
PROTO_UDP = 17

def parse_ip_header(packet):
    ip_header = packet[0:20]
    iph = struct.unpack('!BBHHHBBH4s4s', ip_header)
    version_ihl = iph[0]
    ihl = version_ihl & 0xF
    iph_length = ihl * 4
    protocol = iph[6]
    src_addr = socket.inet_ntoa(iph[8])
    dst_addr = socket.inet_ntoa(iph[9])
    return src_addr, dst_addr, protocol, iph_length

def sniff_packets():
    # Create raw socket to capture all IP packets
    s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)
    s.bind(("0.0.0.0", 0))
    s.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
    # On Windows, enable promiscuous mode
    try:
        s.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)
    except:
        pass

    print("Sniffing started... Press Ctrl+C to stop.\n")

    while True:
        packet, addr = s.recvfrom(65535)
        src, dst, proto, iph_len = parse_ip_header(packet)

        if proto == PROTO_TCP:
            tcp_header = packet[iph_len:iph_len+20]
            tcph = struct.unpack('!HHLLBBHHH', tcp_header)
            sport, dport = tcph[0], tcph[1]
            print(f"TCP  {src}:{sport} -> {dst}:{dport}")

        elif proto == PROTO_UDP:
            udp_header = packet[iph_len:iph_len+8]
            udph = struct.unpack('!HHHH', udp_header)
            sport, dport = udph[0], udph[1]
            print(f"UDP  {src}:{sport} -> {dst}:{dport}")

        elif proto == PROTO_ICMP:
            icmp_header = packet[iph_len:iph_len+4]
            icmph = struct.unpack('!BBH', icmp_header)
            icmp_type, icmp_code = icmph[0], icmph[1]
            print(f"ICMP {src} -> {dst} (type={icmp_type}, code={icmp_code})")

try:
    sniff_packets()
except KeyboardInterrupt:
    print("\nSniffing stopped.")
"""
CodeAlpha Cyber Security Internship - Task 1: Basic Network Sniffer
Captures live network packets and displays key information:
source/destination IPs, protocol, and payload size.

IMPORTANT:
- Must be run with Administrator/root privileges (packet capture requires it).
- On Windows: install Npcap first -> https://npcap.com/#download
- On Linux/Mac: run with sudo -> sudo python3 network_sniffer.py
- Only sniff traffic on networks you own or have explicit permission to monitor.
"""

from scapy.all import sniff, IP, TCP, UDP, ICMP


def process_packet(packet):
    """Called automatically for every captured packet."""
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto_num = packet[IP].proto

        # Identify protocol by number
        if TCP in packet:
            proto_name = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            port_info = f"  Src Port: {src_port} -> Dst Port: {dst_port}"
        elif UDP in packet:
            proto_name = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport
            port_info = f"  Src Port: {src_port} -> Dst Port: {dst_port}"
        elif ICMP in packet:
            proto_name = "ICMP"
            port_info = "  (No ports - ICMP is used for ping/diagnostics)"
        else:
            proto_name = f"Other (proto #{proto_num})"
            port_info = ""

        payload_size = len(packet)

        print("=" * 55)
        print(f"Protocol   : {proto_name}")
        print(f"Source IP  : {src_ip}")
        print(f"Dest IP    : {dst_ip}")
        print(f"Packet Size: {payload_size} bytes")
        if port_info:
            print(port_info)


def start_sniffer(packet_count=20):
    print("=" * 55)
    print("       BASIC NETWORK SNIFFER - CodeAlpha")
    print("=" * 55)
    print(f"Capturing {packet_count} packets... (Ctrl+C to stop early)\n")

    # count=0 would sniff forever; we limit it for a clean demo run
    sniff(prn=process_packet, count=packet_count, store=False)

    print("\n" + "=" * 55)
    print("Capture complete.")
    print("=" * 55)


if __name__ == "__main__":
    start_sniffer(packet_count=20)

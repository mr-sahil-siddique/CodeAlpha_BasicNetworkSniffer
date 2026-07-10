# CodeAlpha Basic Network Sniffer 🌐

A Python-based **Network Packet Sniffer** built as part of the **CodeAlpha Cyber Security Internship**.

## 📌 Description
This tool captures live network packets flowing through your system and displays useful information such as source/destination IP addresses, protocol type (TCP/UDP/ICMP), ports, and packet size — helping understand how data flows across a network.

## ✨ Features
- Captures real-time network traffic using `scapy`
- Identifies protocol type: TCP, UDP, or ICMP
- Displays source & destination IP addresses
- Displays source & destination ports (for TCP/UDP)
- Shows packet size in bytes
- Limits capture to 20 packets per run (safe demo default)

## 🛠 Technologies Used
- Python 3
- `scapy` library
- Core concepts: networking basics, IP/TCP/UDP/ICMP protocols

## ⚠️ Requirements & Setup
1. Install scapy:
   ```bash
   pip install scapy
   ```
2. **Windows users**: install [Npcap](https://npcap.com/#download) first (required for packet capture on Windows).
3. **Must run with Administrator (Windows) or root/sudo (Linux/Mac) privileges** — packet sniffing needs elevated access.

## ▶️ How to Run
```bash
# Windows (run terminal as Administrator)
python network_sniffer.py

# Linux / Mac
sudo python3 network_sniffer.py
```

## 🖥 Sample Output
```
=======================================================
       BASIC NETWORK SNIFFER - CodeAlpha
=======================================================
Capturing 20 packets... (Ctrl+C to stop early)

=======================================================
Protocol   : TCP
Source IP  : 192.168.1.5
Dest IP    : 142.250.190.14
Packet Size: 66 bytes
  Src Port: 51322 -> Dst Port: 443
=======================================================
Protocol   : UDP
Source IP  : 192.168.1.5
Dest IP    : 8.8.8.8
Packet Size: 74 bytes
  Src Port: 55123 -> Dst Port: 53
=======================================================
Protocol   : ICMP
Source IP  : 192.168.1.5
Dest IP    : 192.168.1.1
Packet Size: 98 bytes
  (No ports - ICMP is used for ping/diagnostics)

=======================================================
Capture complete.
=======================================================
```

## ⚖️ Ethical Use Notice
This tool is for **educational purposes only**. Only capture traffic on networks you own or have explicit written permission to monitor. Unauthorized packet sniffing may be illegal in your jurisdiction.

## 📂 Project Structure
```
CodeAlpha_NetworkSniffer/
│── network_sniffer.py
│── README.md
```

## 🎓 Internship
This project was developed as **Task 1** of the Cyber Security Internship at **CodeAlpha**.

## 👤 Author
Sahil — BS Computer Science Student

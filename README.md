# Networking Protocol Implementations 🚀

**Author:** Gokulakrishnan610  

---

## 🧠 Overview

This repository contains multiple programs implemented in **Python** and **C**, showcasing various **Computer Networks** concepts including **TCP/UDP communication**, **Hamming Code error detection**, **Echo and Ping operations**, **Packet Sniffing**, and **Sliding Window Protocols**.

Each file demonstrates a specific client-server communication model or networking mechanism, serving as a useful reference for network programming and protocol simulation.

---

## 📂 Repository Structure

### 💬 Chat Applications
| File | Description |
|------|--------------|
| `Chattcpr.py` | Chat using TCP (Receiver) |
| `Chattcps.py` | Chat using TCP (Sender) |
| `Chatudpr.py` | Chat using UDP (Receiver) |
| `Chatudps.py` | Chat using UDP (Sender) |

These scripts demonstrate **bi-directional chat communication** using both **TCP** and **UDP** protocols, highlighting differences in connection-oriented vs connectionless communication.

---

### 🧩 Hamming Code
| File | Description |
|------|--------------|
| `Hammingr.py` | Hamming Code Receiver |
| `Hammings.py` | Hamming Code Sender |

Implements **Hamming (7,4)** or similar error detection and correction algorithm.  
The sender encodes data bits with redundant bits, and the receiver detects and corrects single-bit errors.

---

### 🔁 Echo Programs
| File | Description |
|------|--------------|
| `echotcpr.py` | Echo using TCP (Receiver) |
| `echotcps.py` | Echo using TCP (Sender) |
| `echoudps.py` | Echo using UDP (Receiver) |
| `echoupdr.py` | Echo using UDP (Sender) |

Simulates **Echo servers and clients** for both TCP and UDP protocols — useful for testing basic connectivity and round-trip data transfer.

---

### 📡 Ping Simulation
| File | Description |
|------|--------------|
| `pingr.py` | Ping Receiver |
| `pings.py` | Ping Sender |

Mimics **ICMP Ping functionality** using sockets. The sender sends echo requests, and the receiver responds, allowing measurement of latency and packet loss.

---

### 🕵️ Packet Sniffing
| File | Description |
|------|--------------|
| `sniff.py` | Packet Sniffer (Full-featured) |
| `sniffs.py` | Packet Sniffer (Socket-only version) |

Captures and analyzes network packets.  
`sniff.py` may use higher-level libraries like `scapy`, while `sniffs.py` demonstrates raw socket packet capture for educational purposes.

---

### ⚙️ Sliding Window Protocols (C Programs)
| File | Description |
|------|--------------|
| `swcomb.c` | Combined Sliding Window Sender & Receiver |
| `swre.c` | Sliding Window Receiver |
| `swsender.c` | Sliding Window Sender |

Implements **Sliding Window ARQ Protocols** (Stop-and-Wait, Go-Back-N, or Selective Repeat) in C.  
These demonstrate reliable data transfer with acknowledgments, sequencing, and retransmissions.

---

## 🧰 Requirements

### Python Files
- Python 3.8+
- Libraries:
  - `socket`
  - `struct`
  - `scapy` *(for sniff.py, if applicable)*

### C Files
- GCC Compiler  
  ```bash
  gcc swsender.c -o swsender
  gcc swre.c -o swre
  gcc swcomb.c -o swcomb

### ▶️ How to Run
🗨️ Chat in TCP

Run the receiver first:

python3 Chattcpr.py


Then run the sender:

python3 Chattcps.py

💬 Chat in UDP

Run the receiver first:

python3 Chatudpr.py


Then run the sender:

python3 Chatudps.py

🧮 Hamming Code

Start the receiver:

python3 Hammingr.py


Start the sender:

python3 Hammings.py

🔁 Echo Program

Run the receiver first (TCP or UDP):

python3 echotcpr.py      # For TCP
python3 echoudps.py      # For UDP


Then run the sender:

python3 echotcps.py      # For TCP
python3 echoupdr.py      # For UDP

📡 Ping Simulation

Start the receiver:

python3 pingr.py


Then start the sender:

python3 pings.py

🕵️ Packet Sniffer

Run either of the following:

python3 sniff.py     # Full-featured
python3 sniffs.py    # Socket-only version

⚙️ Sliding Window Protocol (C)

Compile the programs:

gcc swsender.c -o swsender
gcc swre.c -o swre


Run the receiver first:

./swre &


Then run the sender:

./swsender


For combined operation (both in one file):

gcc swcomb.c -o swcomb
./swcomb

📘 Educational Purpose

These programs are designed for Computer Networks laboratory experiments and help students understand:

Socket programming concepts

Client-server communication models

Error detection and correction mechanisms

Reliable data transmission protocols

🏁 License

This repository is created by Gokulakrishnan K for educational and academic purposes.
Feel free to use or modify with proper credit.

💡 Future Enhancements

GUI-based chat and monitoring tools

Visualization for sliding window operations

Extended packet analysis and logging

🌐 Keywords:

TCP, UDP, Socket Programming, Hamming Code, Sliding Window, Packet Sniffer, Ping, Echo, Network Simulation, C Programming, Python Networking

  

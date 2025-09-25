ES22BTECH11030
R KIRAN KUMAR


Assignment 2: Reliable Data Transfer Protocols

Overview
This assignment implements reliable data transfer protocols over UDP: the Stop-and-Wait (rdt3.0) and Go-Back-N (GBN) protocols. These protocols simulate packet handling and reliable data transfer over an unreliable network.

Network Setup
To simulate network conditions (bandwidth, delay, packet loss) in Mininet, use the following commands in the h1 and h2 terminals:

# Bandwidth and buffer size
sudo tc qdisc add dev h1-eth0 root netem rate 10Mbit limit 100
sudo tc qdisc add dev h2-eth0 root netem rate 10Mbit limit 100

# Propagation delay
sudo tc qdisc change dev h1-eth0 root netem delay 5ms
sudo tc qdisc change dev h2-eth0 root netem delay 5ms

# Packet loss (for Stop-and-Wait only)
sudo tc qdisc change dev h1-eth0 root netem loss 5%
sudo tc qdisc change dev h2-eth0 root netem loss 5%

Protocol Implementations

Stop-and-Wait Protocol
1. File Transfer: The sender reads the file in chunks (1KB), adds a header with a sequence number and EOF flag, and sends each packet over UDP.
2. Acknowledgment Handling: The sender waits for an acknowledgment (ACK) from the receiver before sending the next packet. If a timeout occurs, the sender retransmits the packet.
3. Duplicate Detection: The receiver detects duplicates based on sequence numbers and ignores out-of-order packets, acknowledging only expected packets.
4. Throughput Calculation: The sender calculates throughput as the total file size divided by the time taken.

Go-Back-N Protocol
1. Window-Based Transmission: The sender maintains a window of unacknowledged packets and sends all packets within the window limit.
2. Acknowledgment and Retransmission: The receiver only acknowledges packets received in order. On timeout, the sender retransmits all packets from the last unacknowledged sequence number.
3. Window Sliding: Upon receiving an ACK, the sender slides the window forward.
4. Throughput Calculation: Throughput is calculated similarly to Stop-and-Wait, factoring in only the original file size.

Running the Code

Stop-and-Wait Protocol

1. Start Receiver:
   - Open a terminal and navigate to the stopandwait directory.
   - Run the receiver code:
     python3 yourRollNo_receiverStopWait.py

2. Start Sender:
   - Open another terminal in the same directory.
   - Run the sender code:
     python3 yourRollNo_senderStopWait.py
   - The sender will transmit testFile.jpg to the receiver, which will save it as received_imageSW.jpg.

Go-Back-N Protocol

1. Start Receiver:
   - Open a terminal and navigate to the gobackn directory.
   - Run the receiver code:
     python3 yourRollNo_receiverGBN.py

2. Start Sender:
   - Open another terminal in the same directory.
   - Run the sender code:
     python3 yourRollNo_senderGBN.py
   - The sender will transmit testFile.jpg to the receiver, which will save it as received_imageGBN.jpg.

Experimentation and Observations
For each protocol, experiment with:
- Timeout values in the sender code and observe the number of retransmissions and throughput.
- Network conditions by changing the packet loss rate, bandwidth, or delay in Mininet.

Throughput Calculation
Throughput (in KB/s) is calculated based on the formula:
   - Stop-and-Wait: (file_size / total_time) / 1024
   - Go-Back-N: (file_size / total_time) / 1024



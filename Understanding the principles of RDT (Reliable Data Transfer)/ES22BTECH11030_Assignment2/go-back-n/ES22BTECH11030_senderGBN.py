import socket
import struct
import time
import os


senderIP = "10.0.0.1"
senderPort = 20001
receiverAddressPort = ("10.0.0.2", 20002)
bufferSize = 1024  
window_size = 1
timeout = 0.02  
file_path = "testFile.jpg"  

# Create a UDP socket
socket_udp = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
socket_udp.settimeout(timeout)


base = 0  # Base of the sender window
next_seq_num = 0  # Next sequence number to send
packets = []  # List to hold all packets
start_time = time.time() 
total_bytes_sent = 0
retransmissions = 0
size = os.path.getsize("testFile.jpg")

with open(file_path, "rb") as file:
    while True:
        data = file.read(bufferSize)
        eof_flag = 0 if data else 1
        header = struct.pack('!HB', next_seq_num, eof_flag)
        packet = header + data
        packets.append(packet)
        
        if eof_flag == 1:
            break
        
        next_seq_num += 1

# Reset sequence variables for transmission
next_seq_num = 0
total_packets = len(packets)

while base < total_packets:
    # Send all packets in the window
    while next_seq_num < base + window_size and next_seq_num < total_packets:
        socket_udp.sendto(packets[next_seq_num], receiverAddressPort)
        print("Sent packet {}".format(next_seq_num))
        total_bytes_sent += len(packets[next_seq_num]) - 3  # Subtract 3 bytes for the header
        next_seq_num += 1

    try:
        # Wait for an ACK
        ack_packet, _ = socket_udp.recvfrom(3)
        if len(ack_packet) >= 2:
            ack_sequence_num = struct.unpack('!H', ack_packet[:2])[0]
            print("Received ACK for packet {}".format(ack_sequence_num))

            # Slide the window if the ACK is within the window
            if ack_sequence_num >= base:
                base = ack_sequence_num + 1
    except socket.timeout:
        # Timeout occurred, resend all packets in the window
        print("Timeout! Resending window from base {}".format(base))
        retransmissions += (next_seq_num - base)
        next_seq_num = base  # Reset to base to resend packets in window

# Calculate and print throughput
end_time = time.time()
transfer_time = end_time - start_time
throughput = total_bytes_sent  / transfer_time / 1024
print("Average throughput: {:.2f} KB/s".format(throughput))
print("Total retransmissions:", retransmissions)

socket_udp.close()
print("File transfer complete.")

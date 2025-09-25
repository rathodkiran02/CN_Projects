import socket
import struct
import time
import os

senderIP = "10.0.0.1"
senderPort = 20001
receiverAddressPort = ("10.0.0.2", 20002)
bufferSize = 1024
timeout = 0. 

socket_udp = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
socket_udp.settimeout(timeout)
sequence_number = 0

file_path = "testFile.jpg"  
file_size_kb = os.path.getsize(file_path) / 1024  
start_time = time.time()  
retransmissions = 0

with open(file_path, "rb") as file:
    while True:
        # Read a chunk from the file (up to bufferSize - header size)
        data = file.read(bufferSize - 3) 
        eof_flag = 1 if not data else 0  
        
       
        header = struct.pack('!HB', sequence_number, eof_flag)
        packet = header + data
        
        while True:
            
            socket_udp.sendto(packet, receiverAddressPort)
            try:
                # Wait for acknowledgment
                ack_packet, _ = socket_udp.recvfrom(3)
                ack_sequence_number = struct.unpack('!H', ack_packet[:2])[0]

                
                if ack_sequence_number == sequence_number:
                    sequence_number += 1  
                    break  
            except socket.timeout:
                print("Timeout! Resending packet...")
                retransmissions += 1  

       
        if eof_flag == 1:
            break

# Calculate and print the throughput
end_time = time.time()
transfer_time = end_time - start_time
throughput = file_size_kb / transfer_time  
print("Average throughput: {:.2f} KB/s".format(throughput))
print("Total retransmissions:", retransmissions)

socket_udp.close()
print("File transfer complete.")
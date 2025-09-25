import socket
import struct
receiverIP = "10.0.0.2"
receiverPort = 20002
bufferSize = 1024
socket_udp = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
socket_udp.bind((receiverIP, receiverPort))
print("UDP socket created and listening on", receiverIP, receiverPort)
expected_sequence_number = 0
output_filename = "received_imageSW.jpg"

with open(output_filename, 'wb') as file:
    while True:
        packet, senderAddress = socket_udp.recvfrom(bufferSize)
        if len(packet) < 3:
            
            continue

        sequence_number ,eof_flag= struct.unpack('!HB', packet[:3])

        data = packet[3:]
        if sequence_number == expected_sequence_number:
            file.write(data)
            

            

            # Send ACK
            ack_packet = struct.pack('!H', sequence_number)
            socket_udp.sendto(ack_packet, senderAddress)
            

            
            expected_sequence_number += 1
            
            # Check for end of file
            if eof_flag == 1:
                
                break
        else:
            # Duplicate packet received, ignoring it
            ack_packet = struct.pack('!H', expected_sequence_number - 1)
            socket_udp.sendto(ack_packet, senderAddress)
socket_udp.close()
print("File received successfully.")

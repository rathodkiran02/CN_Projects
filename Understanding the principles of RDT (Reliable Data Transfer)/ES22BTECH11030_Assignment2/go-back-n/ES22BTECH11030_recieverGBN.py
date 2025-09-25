import socket
import struct


receiverIP = "10.0.0.2"
receiverPort = 20002
bufferSize = 1027  

# Create a UDP socket and bind it
socket_udp = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
socket_udp.bind((receiverIP, receiverPort))
print("UDP socket created and listening on", receiverIP, receiverPort)

expected_sequence_number = 0
output_filename = "received_image.jpg"

with open(output_filename, 'wb') as file:
    while True:
        # Receive packet
        packet, senderAddress = socket_udp.recvfrom(bufferSize)
        
        
        if len(packet) < 3:
            print("Received an incomplete packet, ignoring.")
            continue

        # Extract sequence number and EOF flag
        sequence_number, eof_flag = struct.unpack('!HB', packet[:3])
        data = packet[3:]

        if sequence_number == expected_sequence_number:
        
            file.write(data)
            print("Received packet | Seq: {} | Size: {} bytes".format(sequence_number, len(data)))

            # Send ACK for the received packet
            ack_packet = struct.pack('!H', sequence_number)
            socket_udp.sendto(ack_packet, senderAddress)
            print("Sent ACK | Seq: {}".format(sequence_number))

            # Move to the next expected sequence number
            expected_sequence_number += 1

            
            if eof_flag == 1:
                print("End of file received.")
                break
        else:
            # Ignore out-of-order packet but send an ACK for the last in-order packet
            print("Out-of-order packet {} received, ignoring.".format(sequence_number))
            ack_packet = struct.pack('!H', expected_sequence_number - 1)
            socket_udp.sendto(ack_packet, senderAddress)

socket_udp.close()
print("File received successfully.")
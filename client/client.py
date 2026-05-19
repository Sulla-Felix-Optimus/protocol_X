import socket
from helpers.utils import *
from client.argument_parser import *
from client.payload_builder import *
from shared.serialization import *

# parse command line arguments
payload_type, payload_source = parse_arguments()


### Establishing connection to the server ##
server_ip = get_server_ip_address()
port = get_port_number()

client_socket = socket.socket()
client_socket.connect((server_ip, port))

print(f"Connected to server at {server_ip}:{port}")


##### logic of building and sending the payload to the server#####
payload_type_id = get_type_id(payload_type)
if payload_type_id is None:
    client_socket.close()
    exit(1)

payload_size, payload_bytes = build_payload(payload_source)

header_bytes = serialize_header(payload_type_id, payload_size)

client_socket.sendall(header_bytes + payload_bytes)


print(
    f"Sent payload of type {payload_type} and size {payload_size} bytes to the server.")

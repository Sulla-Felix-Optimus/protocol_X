import socket
from helpers.utils import *   
from shared.deserialization import *
from shared.recv_exact import *


net_interface = get_net_interface()
port = get_port_number()


listening_socket = socket.socket()

listening_socket.bind((net_interface, port))
listening_socket.listen()

connected_socket, client_address = listening_socket.accept()

print(
    f"Connection established with "
    f"{client_address[0]}:{client_address[1]}"
)


# ===== RECEIVE HEADER =====

header_size = (
    HEADER_LAYOUT["PAYLOAD_TYPE"] +
    HEADER_LAYOUT["PAYLOAD_SIZE"]
)

print("waiting for header:", header_size)

header_bytes = recv_exact(
    connected_socket,
    header_size
)

print("raw header:", header_bytes)
print("header length:", len(header_bytes))


# ===== DESERIALIZE HEADER =====

payload_type_id, payload_size = \
    deserialize_header(header_bytes)

print("payload_type_id:", payload_type_id)
print("payload_size:", payload_size)


# ===== RECEIVE PAYLOAD =====

print("waiting for payload...")

payload_bytes = recv_exact(
    connected_socket,
    payload_size
)

print("payload received:", len(payload_bytes))


# ===== SAVE FILE =====

extension = CONTENT_LAYOUT_REVERSE[payload_type_id]

filename = f"received_payload.{extension}"

with open(filename, "wb") as file:
    file.write(payload_bytes)

print("saved as:", filename)
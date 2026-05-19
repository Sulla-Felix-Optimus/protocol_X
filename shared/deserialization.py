from shared.protocol import *


def deserialize_header(message_bytes):

    payload_type = int.from_bytes(
        message_bytes[0:HEADER_LAYOUT["PAYLOAD_TYPE"]], byteorder="big")
    payload_size = int.from_bytes(
        message_bytes[HEADER_LAYOUT["PAYLOAD_TYPE"]:
                      HEADER_LAYOUT["PAYLOAD_TYPE"] +
                      HEADER_LAYOUT["PAYLOAD_SIZE"]], byteorder="big")
    return payload_type, payload_size

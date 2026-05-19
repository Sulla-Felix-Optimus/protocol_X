from shared.protocol import *


def serialize_header(payload_type, payload_size):

    header = \
        payload_type.to_bytes(HEADER_LAYOUT["PAYLOAD_TYPE"], byteorder="big") \
        +  \
        payload_size.to_bytes(HEADER_LAYOUT["PAYLOAD_SIZE"], byteorder="big")

    return header

from shared.protocol import *


def get_type_id(payload_type):

    if payload_type in CONTENT_LAYOUT:
        return CONTENT_LAYOUT[payload_type]

    print("Invalid payload type. Supported types are:",
          list(CONTENT_LAYOUT.keys()))
    return None


def build_payload(payload_source):

    with open(payload_source, "rb") as file:
        payload_bytes = file.read()

    payload_size = len(payload_bytes)

    return payload_size, payload_bytes

import sys
from shared.protocol  import CONTENT_LAYOUT


def parse_arguments():
    if len(sys.argv) != 3 or sys.argv[1].lstrip("-").upper() not in CONTENT_LAYOUT:
        print("Usage: python argument_parser.py <payload_type> <payload_source>\n",
              f"where <payload_type> is one of: {CONTENT_LAYOUT.keys()}")
        sys.exit(1)

    payload_type_tmp = sys.argv[1]
    payload_source = sys.argv[2]

    payload_type = payload_type_tmp.lstrip("-").upper()

    return payload_type, payload_source

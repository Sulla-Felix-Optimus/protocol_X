def recv_exact(sock, expected_size):

    received_bytes = b""

    chunk_size = {
        "SIZE_4096": 4096,
        "SIZE_8192": 8192,
        "SIZE_16384": 16384,
        "SIZE_32768": 32768,
        "SIZE_65536": 65536
    }

    while len(received_bytes) < expected_size:

        remaining = expected_size - len(received_bytes)
        print("remaining:", remaining)

        chunk = sock.recv(min(chunk_size["SIZE_65536"], remaining))

        if not chunk:
            raise ConnectionError("Connection closed.")

        received_bytes += chunk

        if len(received_bytes) // (1024 * 100) != \
            (len(received_bytes) - len(chunk)) // (1024 * 100):
            
            print("received:", len(received_bytes))
            print("chunk size:", len(chunk))
            

    return received_bytes
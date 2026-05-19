def get_server_ip_address():
    while True:
        ip_addr = input(
            "Enter the IP adress of the server. By default 127.0.0.1:")
        if ip_addr == "":
            ip_addr = "127.0.0.1"
            return ip_addr
        if ip_addr.count(".") != 3:
            print("[Invalid IP address format. Please enter a valid IP address.]\n")
        else:
            return ip_addr


def get_net_interface():
    while True:
        net_interface = input("Enter the network interface "
                              "(for example: 127.0.0.1, 192.168.1.7, by default: 0.0.0.0):")
        if net_interface == "":
            net_interface = "0.0.0.0"
            return net_interface

        elif net_interface.count(".") != 3:
            print(
                "[Invalid network interface format. Please enter a valid network interface.]\n")
            continue

        else:
            return net_interface


def get_port_number():
    while True:
        port = input(
            "Enter the port number (for example: 8080, by default: 4444):")
        if port == "":
            port = 4444
            return port
        elif not port.isdigit() or not (0 <= int(port) <= 65535):
            print(
                "[Invalid port number. Please enter a valid port number between 0 and 65535.]\n")
            continue
        else:
            return int(port)


# print("Server IP Address: ", get_server_ip_address())
# print("Network Interface: ", get_net_interface())
# print("Port number: ", get_port_number())

import socket
import threading
from output import save_output
from colorama import Fore, init
init(autoreset=True)

common_ports = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NETBIOS",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-ALT"
}

print_lock = threading.Lock()


def scan_port(target, port):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        with print_lock:
            service = common_ports.get(port, "Unknown")
            output = f"[OPEN] {port} → {service}"
            print(Fore.GREEN + output)
            save_output(output)

    s.close()


def scan_ports(target, start_port, end_port):

    print(Fore.YELLOW + "[+] Starting Fast Port Scan...")

    threads = []

    for port in range(start_port, end_port + 1):

        t = threading.Thread(target=scan_port, args=(target, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

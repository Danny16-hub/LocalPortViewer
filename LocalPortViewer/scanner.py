import socket
from concurrent.futures import ThreadPoolExecutor

# A short list of common TCP ports, checked only on this computer.
COMMON_PORTS = [
    21, 22, 23, 25, 53, 80, 110, 135, 139, 143,
    443, 445, 3306, 3389, 8080
]

def scan_port(host, port, timeout=0.7):
    """Return the port if a TCP connection succeeds; otherwise return None."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        if sock.connect_ex((host, port)) == 0:
            return port
    return None

def scan(host="127.0.0.1", ports=None, workers=20):
    """Scan the supplied ports on loopback only."""
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise ValueError("This learning project is restricted to localhost.")
    ports = COMMON_PORTS if ports is None else list(ports)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = pool.map(lambda port: scan_port("127.0.0.1", port), ports)
    return sorted(port for port in results if port is not None)

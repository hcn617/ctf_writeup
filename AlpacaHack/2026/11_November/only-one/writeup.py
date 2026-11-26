"""Only one

問題url: https://alpacahack.com/daily/challenges/only-one

問題文: 1文字だけ！
"""
import socket
import string

# spawned challenge server
HOST = "34.170.146.252"
PORT = 59916

payloads = string.printable


def recv_all(sock: socket.socket, timeout: float = 0.5) -> str:
    sock.settimeout(timeout)
    chunks = []
    while True:
        try:
            data = sock.recv(4096)
            if not data:
                break
            chunks.append(data)
        except socket.timeout:
            break
    return b"".join(chunks).decode("utf-8", errors="replace")


def main():
    for payload in payloads:
        with socket.create_connection((HOST, PORT), timeout=3.0) as sock:
            _ = recv_all(sock, timeout=0.2)  # 先頭の "$ " を回収
            sock.sendall((payload + "\n").encode("utf-8"))
            out = recv_all(sock, timeout=0.5)

        print(f"=== input: {payload} ===")
        if "Alpaca" in out:
            print(out)
        else:
            print("ng...")


if __name__ == "__main__":
    main()

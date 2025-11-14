import socket
from crypto_utils import xor_bytes as xor_decrypt

KEY_FILE = "final_key.bin"

def load_key():
    with open(KEY_FILE, "rb") as f:
        return f.read()

def main():
    key = load_key()

    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind(("0.0.0.0", 5000))

    print("[Bob] Listening on UDP port 5000...")

    received_ids = set()

    while True:
        data, addr = server.recvfrom(4096)

        parts = data.split(b"|", 1)
        msg_id = parts[0].decode()
        encrypted = parts[1]

        # 重複受信チェック
        if msg_id in received_ids:
            print(f"[Bob] Duplicate #{msg_id}, ignoring.")
            server.sendto(b"OK", addr)
            continue

        received_ids.add(msg_id)

        decrypted = xor_decrypt(encrypted, key)
        print(f"[Bob] Received #{msg_id}: {decrypted.decode(errors='ignore')}")

        # ACK返信（受信成功）
        server.sendto(b"OK", addr)

if __name__ == "__main__":
    main()

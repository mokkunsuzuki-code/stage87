import socket
from crypto_utils import xor_bytes as xor_encrypt

import time

KEY_FILE = "final_key.bin"

def load_key():
    with open(KEY_FILE, "rb") as f:
        return f.read()

def main():
    key = load_key()

    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    client.settimeout(2.0)  # Bobから2秒応答なければ再送

    msg = input("送信するメッセージを入力してください: ").encode()

    encrypted = xor_encrypt(msg, key)

    msg_id = "1"
    packet = msg_id.encode() + b"|" + encrypted

    max_retries = 3
    attempt = 0

    while attempt < max_retries:
        client.sendto(packet, ("127.0.0.1", 5000))
        print(f"[Alice] Sending #{msg_id} (attempt {attempt + 1})...")

        try:
            ack = client.recvfrom(1024)[0]
            if ack == b"OK":
                print("[Alice] Delivery successful!")
                return
        except socket.timeout:
            print("[Alice] No response… retrying...")
            attempt += 1
            time.sleep(1)

    print("[Alice] Failed to deliver message after retries.")

if __name__ == "__main__":
    main()


import socket
import rsa
from T3 import des_encrypt, des_decrypt

def get_receiver_public_key(ip, port):
    print("[*] Mengambil public key dari receiver...")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((ip, port))
        s.sendall(b"REQUEST_PUBLIC_KEY")

        data = s.recv(4096)
        print("[+] Public key diterima.")

        public_key = rsa.PublicKey.load_pkcs1(data)
        return public_key


def send_encrypted_data(ip, port, payload):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((ip, port))
        s.sendall(payload.encode('utf-8'))


def main():
    print("\nRSA SENDER ")
    ip = input("Masukkan IP receiver: ").strip()
    port = 65432

    # --- Ambil public key receiver ---
    receiver_public_key = get_receiver_public_key(ip, port)

    while True:
        print("\nMENU SENDER ")
        print("1. Encrypt dengan DES dan kirim ciphertext")
        print("2. Decrypt dengan DES dan kirim plaintext")
        print("3. Exit")

        choice = input("Pilih (1/2/3): ").strip()
        if choice == "3":
            print("Sender dihentikan.")
            break

        # Secret key DES
        secret_key = input("Masukkan secret key DES (8 char): ").strip()
        if len(secret_key) != 8:
            print("Secret key harus 8 karakter.")
            continue

        # Encrypt secret key menggunakan RSA
        encrypted_secret_key = rsa.encrypt(secret_key.encode(), receiver_public_key)

        if choice == "1":     # ENCRYPT
            plaintext = input("Masukkan plaintext: ")
            ciphertext = des_encrypt(plaintext, secret_key)

            print(f"\nCiphertext DES: {ciphertext}")
            print("Secret key dienkripsi dengan RSA dan dikirim.")

            payload = "ENCRYPT|" + encrypted_secret_key.hex() + "|" + ciphertext
            send_encrypted_data(ip, port, payload)

        elif choice == "2":   # DECRYPT
            ciphertext = input("Masukkan ciphertext (hex): ")
            plaintext = des_decrypt(ciphertext, secret_key)

            print(f"\n Plaintext DES: {plaintext}")
            print("Secret key dienkripsi dengan RSA dan dikirim.")

            payload = "DECRYPT|" + encrypted_secret_key.hex() + "|" + plaintext
            send_encrypted_data(ip, port, payload)

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()

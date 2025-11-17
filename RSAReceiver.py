import socket
import rsa
from T3 import des_encrypt, des_decrypt

HOST = "0.0.0.0"
PORT = 65432

# Generate RSA key pair
public_key, private_key = rsa.newkeys(1024)


def send_public_key(conn):
    pem = public_key.save_pkcs1()
    conn.sendall(pem)


def main():
    print("RSA RECEIVER")
    print("Receiver siap dan menunggu koneksi")

    while True:
        print("\nMENU RECEIVER")
        print("1. Mode Encrypt (menampilkan plaintext dari sender)")
        print("2. Mode Decrypt (menampilkan ciphertext dari sender)")
        print("3. Exit")

        choice = input("Pilih (1/2/3): ").strip()
        if choice == "3":
            print("Receiver dihentikan.")
            break

        print("Menunggu data")

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((HOST, PORT))
            s.listen(1)
            conn, addr = s.accept()

            with conn:
                print(f"Terhubung dari {addr}")

                request = conn.recv(4096)

                # --- Sender meminta public key ---
                if request == b"REQUEST_PUBLIC_KEY":
                    send_public_key(conn)
                    print("Public key terkirim.")
                    continue

                # --- Sender mengirim data DES ---
                data = request.decode('utf-8')
                mode, rsa_key_hex, content = data.split("|", 2)

                # Decrypt RSA secret key
                encrypted_secret_key = bytes.fromhex(rsa_key_hex)
                secret_key = rsa.decrypt(encrypted_secret_key, private_key).decode()

                print(f"Secret key berhasil didekripsi: {secret_key}")

                if choice == "1":  # MODE ENCRYPT
                    print(f"Plaintext diterima: {content}")
                    ciphertext = des_encrypt(content, secret_key)
                    print(f"Ciphertext DES: {ciphertext}")

                elif choice == "2":  # MODE DECRYPT
                    print(f"Ciphertext diterima: {content}")
                    plaintext = des_decrypt(content, secret_key)
                    print(f"Plaintext DES: {plaintext}")

                else:
                    print("Mode tidak dikenal.")


if __name__ == "__main__":
    main()

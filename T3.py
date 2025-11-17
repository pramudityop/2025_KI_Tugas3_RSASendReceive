

# Tabel Permutasi dan S-Box untuk DES

IP = [58,50,42,34,26,18,10,2,
      60,52,44,36,28,20,12,4,
      62,54,46,38,30,22,14,6,
      64,56,48,40,32,24,16,8,
      57,49,41,33,25,17,9,1,
      59,51,43,35,27,19,11,3,
      61,53,45,37,29,21,13,5,
      63,55,47,39,31,23,15,7]

FP = [40,8,48,16,56,24,64,32,
      39,7,47,15,55,23,63,31,
      38,6,46,14,54,22,62,30,
      37,5,45,13,53,21,61,29,
      36,4,44,12,52,20,60,28,
      35,3,43,11,51,19,59,27,
      34,2,42,10,50,18,58,26,
      33,1,41,9,49,17,57,25]

E = [32,1,2,3,4,5,4,5,6,7,8,9,
     8,9,10,11,12,13,12,13,14,15,16,17,
     16,17,18,19,20,21,20,21,22,23,24,25,
     24,25,26,27,28,29,28,29,30,31,32,1]

P = [16,7,20,21,29,12,28,17,
     1,15,23,26,5,18,31,10,
     2,8,24,14,32,27,3,9,
     19,13,30,6,22,11,4,25]

PC1 = [57,49,41,33,25,17,9,
        1,58,50,42,34,26,18,
       10,2,59,51,43,35,27,
       19,11,3,60,52,44,36,
       63,55,47,39,31,23,15,
        7,62,54,46,38,30,22,
       14,6,61,53,45,37,29,
       21,13,5,28,20,12,4]

PC2 = [14,17,11,24,1,5,
        3,28,15,6,21,10,
       23,19,12,4,26,8,
       16,7,27,20,13,2,
       41,52,31,37,47,55,
       30,40,51,45,33,48,
       44,49,39,56,34,53,
       46,42,50,36,29,32]

SHIFT_SCHEDULE = [1,1,2,2,2,2,2,2,
                  1,2,2,2,2,2,2,1]

# S-Boxes
S_BOXES = [
    [[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
     [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
     [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
     [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]],

    [[15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
     [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
     [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
     [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9]],

    [[10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
     [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
     [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
     [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12]],

    [[7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
     [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
     [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
     [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14]],

    [[2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
     [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
     [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
     [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3]],

    [[12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
     [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
     [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
     [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13]],

    [[4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
     [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
     [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
     [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12]],

    [[13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
     [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
     [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
     [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11]]
]

# Helpers untuk Konversi dan Permutasi

def string_to_bitlist(s):
    return [int(b) for c in s.encode() for b in bin(c)[2:].zfill(8)] # Ganti text ke bitlist dari string ke ASCII

def bitlist_to_string(b):
    return ''.join(chr(int(''.join(map(str, b[i:i+8])), 2)) for i in range(0, len(b), 8)) #kebalikannya yang atas

def permute(bits, table):
    return [bits[i-1] for i in table] # fungsi permutasi pake urutan indeks dari tabel

def xor(a, b):
    return [x ^ y for x, y in zip(a, b)] #fungsi untuk XOR dua list bit

def left_shift(lst, n):
    return lst[n:] + lst[:n] #Melakukan rotasi kiri sebanyak N ( kalo n=2, berarti 1 2 3 4 5 jadi 3 4 5 1 2)

# Generasi Subkeys

def generate_subkeys(key_bits):
    perm = permute(key_bits, PC1) # ambil 56 bit dari 64 bit key
    C, D = perm[:28], perm[28:] # bagi jadi dua bagian 28 bit
    keys = []
    for shift in SHIFT_SCHEDULE:
        C = left_shift(C, shift)
        D = left_shift(D, shift) #rotasi kiri pakai fungsi dari helper
        keys.append(permute(C + D, PC2)) #gabung lagi terus permutasi pake PC2 biar dapet 48 bit subkey
    return keys #return 16 hasil subkeys dari 48 bit subkey dari round 1-16

# Fungsi DES Rounds dan Feistel

def sbox_substitution(bits):
    out = []
    for i in range(8):
        block = bits[i*6:(i+1)*6] # pisah 48 bit jadi 8 blok 6 bit
        row = (block[0] << 1) | block[5] # baris diambil dari bit 1 dan 6 untuk menentukan baris S-Box
        col = int(''.join(map(str, block[1:5])), 2)  #baris diambil dari bit ke 2-5 untuk menentukan kolom S-Box
        val = S_BOXES[i][row][col] #ambil nilai dari S-Box dari baris dan kolom dengan fungsi atas
        out.extend([int(x) for x in bin(val)[2:].zfill(4)]) #konversi balik ke 4 bit dan disimpan ke output list
    return out

def feistel(right, subkey):
    expanded = permute(right, E) #Bit Expansion dari tabel E diperluas buat permutasi jadi 48 bit biar bisa di XOR sama subkey
    mixed = xor(expanded, subkey) # XOR antara hasil ekspansi dan subkey
    substituted = sbox_substitution(mixed) #hasil XOR dibalikin jadi 32 bit pake S-Box
    return permute(substituted, P) #hasil substituted sama tabel P dijadiin parameter untuk fungsi permute

def des_rounds(block_bits, subkeys, decrypt=False):
    bits = permute(block_bits, IP) #fungsi permute dipake dengan tabel IP buat permutasi awal
    L, R = bits[:32], bits[32:] # pisah 32 bit kiri sama kanan
    keys = reversed(subkeys) if decrypt else subkeys # penentuan urutan subkey dipake buat dekripsi atau enkripsi
    for k in keys:
        L, R = R, xor(L, feistel(R, k)) # L baru jadi R lama, R baru jadi L lama lalu XOR hasil feistel
    return permute(R + L, FP) #gabung R dan L terus permutasi pake tabel FP buat permutasi akhir

# Padding untuk plaintext
# biar kalau text tidak kelipatan 8, ditambahin karakter padding jadi program bisa tetep jalan

def pad_text(text):
    pad = 8 - (len(text) % 8) #ngitung jumlah padding yang dibutuhkan
    return text + chr(pad) * pad #tambahin kekurangan padding ke text

def unpad_text(text):
    return text[:-ord(text[-1])] #ngilangin padding dari text

# Fungsi Encrypt dan Decrypt

def des_encrypt(plaintext, key):
    key_bits = string_to_bitlist(key) # konversi key ke bitlist pakai fungsi dari helper
    subkeys = generate_subkeys(key_bits) # generate subkeys dari key bitlist
    text = pad_text(plaintext) # padding plaintext biar kelipatan 8
    result = []
    for i in range(0, len(text), 8):
        block = string_to_bitlist(text[i:i+8])
        result.extend(des_rounds(block, subkeys)) #loop per 8 karakter blok, dikonversi ke 64 bit trus di hasil ditambahin ke result untuk tiap blok
    return ''.join(f"{int(''.join(map(str, result[i:i+8])), 2):02x}" for i in range(0, len(result), 8)) #konversi hasil bitlist ke hex string

def des_decrypt(cipher_hex, key):
    key_bits = string_to_bitlist(key) # konversi key ke bitlist
    subkeys = generate_subkeys(key_bits) # generate subkeys dari key bitlist
    
    cipher_bits = bin(int(cipher_hex, 16))[2:]  # Konversi hex langsung ke bit string tanpa decode
    
    cipher_bits = cipher_bits.zfill((len(cipher_bits) + 63) // 64 * 64) # Padding dengan nol di depan
    cipher_bits = [int(b) for b in cipher_bits] # Agar panjang bit sesuai kelipatan 64

    result = []
    for i in range(0, len(cipher_bits), 64): #loop per 64 bit
        block = cipher_bits[i:i+64] #ambil 64 bit per blok
        result.extend(des_rounds(block, subkeys, decrypt=True)) #loop per 64 bit blok, di decrypt pake fungsi des_rounds

    text = bitlist_to_string(result) #konversi hasil bitlist ke string
    return unpad_text(text) #hapus padding dari text


# Program Utama/Main Loop

def main():
    print("DES Encrypt dan Decrypt")
    while True:
        print("\nMenu:")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Pilih opsi (1/2/3): ").strip()

        if choice == "3":
            print("\n Program selesai. Terima kasih!")
            break

        key = input("Masukkan key (8 karakter): ").strip()
        if len(key) != 8:
            print(" Key harus tepat 8 karakter.")
            continue

        if choice == "1":
            plaintext = input("Masukkan plaintext: ")
            encrypted = des_encrypt(plaintext, key)
            print("\n Encrypted (Hex):", encrypted)

        elif choice == "2":
            cipher_hex = input("Masukkan encrypted hex: ").strip()
            try:
                decrypted = des_decrypt(cipher_hex, key)
                print("\n Decrypted Text:", decrypted)
            except Exception as e:
                print("Gagal decrypt:", e)

        else:
            print("Pilihan tidak valid. Coba lagi.")

if __name__ == "__main__":
    main()

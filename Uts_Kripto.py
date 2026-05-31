import time
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# =====================
# Data yang akan dienkripsi
# =====================
plaintext = b"Hello world "

print("PLAINTEXT:")
print(plaintext.decode())

# ==================================================
# SIMETRIS (AES melalui Fernet)
# ==================================================
print("\n===== AES / FERNET =====")

key = Fernet.generate_key()
cipher = Fernet(key)

start_encrypt = time.perf_counter()
ciphertext_fernet = cipher.encrypt(plaintext)
end_encrypt = time.perf_counter()

encrypt_time_fernet = end_encrypt - start_encrypt

start_decrypt = time.perf_counter()
decrypted_fernet = cipher.decrypt(ciphertext_fernet)
end_decrypt = time.perf_counter()

decrypt_time_fernet = end_decrypt - start_decrypt

print("Ciphertext :", ciphertext_fernet)
print("Ukuran Ciphertext :", len(ciphertext_fernet), "byte")
print("Waktu Encrypt :", encrypt_time_fernet, "detik")
print("Waktu Decrypt :", decrypt_time_fernet, "detik")

# ==================================================
# ASIMETRIS (RSA)
# ==================================================
print("\n===== RSA =====")

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

start_encrypt = time.perf_counter()
ciphertext_rsa = public_key.encrypt(
    plaintext,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
end_encrypt = time.perf_counter()

encrypt_time_rsa = end_encrypt - start_encrypt

start_decrypt = time.perf_counter()
decrypted_rsa = private_key.decrypt(
    ciphertext_rsa,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
end_decrypt = time.perf_counter()

decrypt_time_rsa = end_decrypt - start_decrypt

print("Ciphertext :", ciphertext_rsa)
print("Ukuran Ciphertext :", len(ciphertext_rsa), "byte")
print("Waktu Encrypt :", encrypt_time_rsa, "detik")
print("Waktu Decrypt :", decrypt_time_rsa, "detik")

# ==================================================
# TABEL PERBANDINGAN
# ==================================================
print("\n===== TABEL PERBANDINGAN =====")

print("{:<15} {:<20} {:<20} {:<15}".format(
    "Metode",
    "Encrypt (detik)",
    "Decrypt (detik)",
    "Ukuran"
))

print("{:<15} {:<20.8f} {:<20.8f} {:<15}".format(
    "AES/Fernet",
    encrypt_time_fernet,
    decrypt_time_fernet,
    str(len(ciphertext_fernet)) + " byte"
))

print("{:<15} {:<20.8f} {:<20.8f} {:<15}".format(
    "RSA",
    encrypt_time_rsa,
    decrypt_time_rsa,
    str(len(ciphertext_rsa)) + " byte"
))
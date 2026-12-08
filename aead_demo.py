"""AES-256-GCM va ChaCha20-Poly1305 AEAD rejimlarida yaxlitlik nazorati."""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag

msg = open("msg.txt", "rb").read().strip()
aad = b"seq=0017;from=bank-a.lab.uz"          # shifrlanmaydi, lekin himoyalanadi

for name, cls in (("AES-256-GCM", AESGCM), ("ChaCha20-Poly1305", ChaCha20Poly1305)):
    key = cls.generate_key(bit_length=256) if cls is AESGCM else cls.generate_key()
    aead, nonce = cls(key), os.urandom(12)
    out = aead.encrypt(nonce, msg, aad)
    ct, tag = out[:-16], out[-16:]
    print(f"=== {name} ===")
    print("nonce (96 bit)  :", nonce.hex())
    print("shifrmatn       :", ct.hex()[:48] + "...", f"({len(ct)} bayt)")
    print("tag (128 bit)   :", tag.hex())
    print("1) to'g'ri paket:", aead.decrypt(nonce, out, aad).decode())
    bad = bytearray(out); bad[3] ^= 0x01           # shifrmatnda 1 bit o'zgartirildi
    for label, c, a in (("2) 1 bit o'zgargan shifrmatn", bytes(bad), aad),
                        ("3) o'zgargan AAD (seq=0018)", out, b"seq=0018;from=bank-a.lab.uz")):
        try:
            aead.decrypt(nonce, c, a); print(label, "-> qabul qilindi")
        except InvalidTag:
            print(f"{label:30s}-> InvalidTag: paket rad etildi")
    print()

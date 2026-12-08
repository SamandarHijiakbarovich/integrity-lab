"""CRC32 (kalitsiz nazorat yig'indisi) va HMAC-SHA256 ni hujumchi nuqtai nazaridan taqqoslash."""
import zlib, hmac, hashlib, os

key = bytes.fromhex(open("hmac.key").read().strip())
orig = open("msg.txt", "rb").read()

# --- Yuboruvchi
crc = zlib.crc32(orig)
tag = hmac.new(key, orig, hashlib.sha256).hexdigest()
print("Yuborilgan xabar :", orig.decode().strip())
print(f"CRC32            : {crc:08x}")
print(f"HMAC-SHA256      : {tag}")

# --- Hujumchi (kalitni bilmaydi): summani o'zgartiradi
fake = orig.replace(b"1 500 000", b"9 500 000")
fake_crc = zlib.crc32(fake)                       # CRC ni qayta hisoblash oson
fake_tag = hmac.new(os.urandom(32), fake, hashlib.sha256).hexdigest()  # kalitsiz taxmin
print("\n[MITM] O'zgartirilgan xabar:", fake.decode().strip())

# --- Qabul qiluvchi
print("\nQabul qiluvchida tekshiruv:")
print(f"  CRC32 : hisoblangan {zlib.crc32(fake):08x} == kelgan {fake_crc:08x} ->",
      "QABUL QILINDI (o'zgarish sezilmadi!)" if zlib.crc32(fake) == fake_crc else "rad etildi")
ok = hmac.compare_digest(hmac.new(key, fake, hashlib.sha256).hexdigest(), fake_tag)
print("  HMAC  :", "qabul qilindi" if ok else "RAD ETILDI - xabar yaxlitligi buzilgan")

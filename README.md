# integrity-lab

Tarmoqda uzatilayotgan axborot yaxlitligini ta'minlovchi kriptografik algoritmlar bo'yicha tajriba skriptlari.
"Kriptografiya usullari" fani, 1-mustaqil ish (2-variant).

| Skript | Nimani ko'rsatadi |
|---|---|
| `crc_vs_hmac.py` | MITM hujumchisi xabarni o'zgartirib CRC-32 ni qayta hisoblaydi - qabul qilinadi; HMAC-SHA256 esa rad etadi |
| `length_ext.py` | `SHA256(kalit ‖ xabar)` ko'rinishidagi MAC ga qarshi uzunlikni kengaytirish hujumi (SHA-256 siqish funksiyasi qo'lda yozilgan); HMAC ga qarshi ishlamasligi |
| `aead_demo.py` | AES-256-GCM va ChaCha20-Poly1305: 1 bit o'zgargan shifrmatn va o'zgargan AAD `InvalidTag` bilan rad etiladi |
| `run_openssl.sh` | `sha256sum`, SHA3-256, ko'chki effekti, `openssl mac` (HMAC), TLS 1.3 to'plamlari, `openssl speed` |

## Ishga tushirish

```bash
pip install -r requirements.txt          # faqat aead_demo.py uchun (cryptography)
printf "To'lov topshirig'i: hisob 20208000900123456789, summa 1 500 000 so'm\n" > msg.txt
openssl rand -hex 32 > hmac.key
python3 crc_vs_hmac.py
python3 length_ext.py
python3 aead_demo.py
bash run_openssl.sh
```

Sinalgan muhit: Ubuntu 26.04 LTS, Python 3.14, OpenSSL 3.5.5, cryptography 46.

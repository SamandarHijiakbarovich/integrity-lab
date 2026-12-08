#!/usr/bin/env bash
# OpenSSL yordamida xesh, HMAC va AEAD algoritmlarini tekshirish.
set -u
[[ -f msg.txt ]] || printf "To'lov topshirig'i: hisob 20208000900123456789, summa 1 500 000 so'm\n" > msg.txt
[[ -f hmac.key ]] || openssl rand -hex 32 > hmac.key

echo "== Xesh qiymatlari va ko'chki effekti"
sha256sum msg.txt
openssl dgst -sha3-256 msg.txt
sed 's/1 500 000/9 500 000/' msg.txt > msg2.txt
sha256sum msg2.txt
python3 - <<'EOF'
import hashlib as h
a = int(h.sha256(open('msg.txt', 'rb').read()).hexdigest(), 16)
b = int(h.sha256(open('msg2.txt', 'rb').read()).hexdigest(), 16)
print('Farqli bitlar soni:', bin(a ^ b).count('1'), '/ 256')
EOF

echo "== HMAC-SHA256"
openssl mac -digest SHA256 -macopt hexkey:"$(cat hmac.key)" -in msg.txt HMAC | tee msg.tag
t2=$(openssl mac -digest SHA256 -macopt hexkey:"$(cat hmac.key)" -in msg2.txt HMAC)
[[ "$t2" == "$(cat msg.tag)" ]] && echo "MOS: xabar o'zgarmagan" || echo "MOS EMAS: xabar yaxlitligi buzilgan!"

echo "== TLS 1.3 shifr to'plamlari va SSH MAC lari"
openssl ciphers -s -tls1_3 -v | awk '{print $1, $2, $5}'
command -v ssh >/dev/null && ssh -G localhost | grep -E '^(ciphers|macs) '

echo "== Tezlik (16384 baytli bloklar, ming bayt/s)"
for a in md5 sha1 sha256 sha512 sha3-256; do openssl speed -seconds 1 -bytes 16384 -evp $a 2>/dev/null | tail -1; done
for a in aes-256-gcm chacha20-poly1305; do openssl speed -seconds 1 -bytes 16384 -aead -evp $a 2>/dev/null | tail -1; done
openssl speed -seconds 1 -bytes 16384 -hmac sha256 2>/dev/null | tail -1

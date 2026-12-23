---
title: Nginx - Generate a TLS Certificate
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Nginx - Generate a TLS Certificate

mkdir -p ~/.config/quiz
PUBLIC_IP="203.0.113.42"     # ← replace with YOUR public IP
                             # get it: curl -s ifconfig.me

openssl req -x509 -nodes -days 3650 -newkey rsa:2048 \
    -keyout ~/.config/quiz/quiz.key \
    -out    ~/.config/quiz/quiz.pem \
    -subj   "/CN=$PUBLIC_IP" \
    -addext "subjectAltName=IP:$PUBLIC_IP"

chmod 600 ~/.config/quiz/quiz.key
chmod 644 ~/.config/quiz/quiz.pem



Verify the SAN entry is present — this is what modern browsers actually check:
bash

openssl x509 -in ~/.config/quiz/quiz.pem -noout -text | grep -A1 "Subject Alternative"

If the SAN is missing, browsers will refuse the cert without offering "proceed anyway". Regenerate if so.

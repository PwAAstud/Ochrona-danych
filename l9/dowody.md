## CA

openssl genpkey \
    -algorithm RSA \
    -aes-256-cbc \
    -pkeyopt rsa_keygen_bits:3072 \
    -out ca.key

openssl pkey -in ca.key -text -noout

openssl req -x509 -new \
    -key ca.key \
    -sha256 \
    -days 30 \
    -out ca.crt \
    -subj "/CN=Lab9 CA PwAAstud" \
    -addext "basicConstraints=critical,CA:TRUE" \
    -addext "keyUsage=critical,keyCertSign,cRLSign"

openssl x509 -in ca.crt -text -noout

openssl x509 -in ca.crt -noout -dates

openssl verify -CAfile ca.crt ca.crt

## serwer
openssl genpkey \
    -algorithm RSA \
    -pkeyopt rsa_keygen_bits:3072 \
    -out serwer.key

openssl req \
    -new \
    -key serwer.key \
    -out serwer.csr

openssl pkey -in serwer.key -check -noout

openssl req -in serwer.csr -verify -noout -text

## podpisanie certa serwera przez CA
openssl x509 -req \
    -in serwer.csr \
    -CA ca.crt \
    -CAkey ca.key \
    -CAcreateserial \
    -out serwer.crt \
    -days 30 \
    -sha256 \
    -extfile serwer.ext

openssl x509 -in serwer.crt -noout -text

openssl verify -CAfile ca.crt serwer.crt

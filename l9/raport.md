# C1

1. dowody.md:3, dowody.md:11
2. dowody.md:27, dowody.md:32
3. dowody.md:42
4. 
    - **Issuer**: CN = Lab9 CA PwAAstud
    - **Subject**: C = pl, ST = Some-State, L = war, O = pw, OU = lab, CN = localhost, emailAddress = a@a
    - X509v3 **Subject Alternative Name**: DNS:localhost \
    - X509v3 **Extended Key Usage**: TLS Web Server Authentication

dlaczego certyfikat serwera ma mieć `CA:FALSE`? \
Z tego powodu że serwer nie powien moc werifikować innych serwerów, jako że nie jest urzędem weryfikójącym

# C2

- artur@below:~/zadanie 9/pliki-dla-studentow$ curl -sS -o /dev/null -w "%{http_code}\n"   --cacert ./pki/ca.crt https://localhost:8443/
200

- artur@below:~/zadanie 9/pliki-dla-studentow$ curl -sS -o /dev/null -w "%{http_code}\n" \
  https://localhost:8443/
curl: (60) SSL certificate problem: unable to get local issuer certificate
More details here: https://curl.se/docs/sslcerts.html
curl failed to verify the legitimacy of the server and therefore could not
establish a secure connection to it. To learn more about this situation and
how to fix it, please visit the web page mentioned above.
000

- artur@below:~/zadanie 9/pliki-dla-studentow$ curl -sS -o /dev/null -w "%{http_code}\n" \
  --cacert ./pki/ca.crt https://127.0.0.1:8443/
curl: (60) SSL: no alternative certificate subject name matches target host name '127.0.0.1'
More details here: https://curl.se/docs/sslcerts.html
curl failed to verify the legitimacy of the server and therefore could not
establish a secure connection to it. To learn more about this situation and
how to fix it, please visit the web page mentioned above.
000

---

artur@below:~/zadanie 9/pliki-dla-studentow$ sudo docker compose exec web sh -c "
openssl s_client -connect localhost:8443 -CAfile /pki/ca.crt -verify_hostname loc
alhost -verify_return_error -brief </dev/null"
Connecting to ::1
Can't use SSL_get_servername
CONNECTION ESTABLISHED
Protocol version: **TLSv1.3**
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: C=pl, ST=Some-State, L=war, O=pw, OU=lab, CN=localhost, emailAddress=a@a
Hash used: SHA256
Signature type: rsa_pss_rsae_sha256
**Verification: OK**
Verified peername: localhost
Negotiated TLS1.3 group: X25519MLKEM768
DONE

Co sprawdza klient poza poprawnym podpisem certyfikatu? \
Klient sprawdza cały łąncuch certyfikatów oraz czy nazwa domeny pokrywa się z certyfokatem

# C3

artur@below:~/zadanie 9/pliki-dla-studentow$ curl -v --cacert ./pki/ca.crt https://localhost:9443/
```
* Host localhost:9443 was resolved.
* IPv6: ::1
* IPv4: 127.0.0.1
*   Trying [::1]:9443...
* connect to ::1 port 9443 from ::1 port 42368 failed: Connection refused
*   Trying 127.0.0.1:9443...
* Connected to localhost (127.0.0.1) port 9443
* ALPN: curl offers h2,http/1.1
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
*  CAfile: ./pki/ca.crt
*  CApath: /etc/ssl/certs
* OpenSSL SSL_connect: SSL_ERROR_SYSCALL in connection to localhost:9443 
* Closing connection
curl: (35) OpenSSL SSL_connect: SSL_ERROR_SYSCALL in connection to localhost:9443
``` 

artur@below:~/zadanie 9/pliki-dla-studentow$ curl -v --cacert ./pki/ca.crt   --cert ./pki/klient.crt   --key ./pki/klient.key   https://localhost:9443/
```
* Host localhost:9443 was resolved.
* IPv6: ::1
* IPv4: 127.0.0.1
*   Trying [::1]:9443...
* connect to ::1 port 9443 from ::1 port 51462 failed: Connection refused
*   Trying 127.0.0.1:9443...
* Connected to localhost (127.0.0.1) port 9443
* ALPN: curl offers h2,http/1.1
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
*  CAfile: ./pki/ca.crt
*  CApath: /etc/ssl/certs
* TLSv1.3 (IN), TLS handshake, Server hello (2):
* TLSv1.3 (IN), TLS handshake, Encrypted Extensions (8):
* TLSv1.3 (IN), TLS handshake, Request CERT (13):
* TLSv1.3 (IN), TLS handshake, Certificate (11):
* TLSv1.3 (IN), TLS handshake, CERT verify (15):
* TLSv1.3 (IN), TLS handshake, Finished (20):
* TLSv1.3 (OUT), TLS change cipher, Change cipher spec (1):
* TLSv1.3 (OUT), TLS handshake, Certificate (11):
* TLSv1.3 (OUT), TLS handshake, CERT verify (15):
* TLSv1.3 (OUT), TLS handshake, Finished (20):
* SSL connection using TLSv1.3 / TLS_AES_256_GCM_SHA384 / X25519 / RSASSA-PSS
* ALPN: server accepted http/1.1
* Server certificate:
*  subject: C=pl; ST=Some-State; L=war; O=pw; OU=lab; CN=localhost; emailAddress=a@a
*  start date: Dec  3 19:32:53 2026 GMT
*  expire date: Jan  2 19:32:53 2027 GMT
*  subjectAltName: host "localhost" matched cert's "localhost"
*  issuer: CN=Lab9 CA PwAAstud
*  SSL certificate verify ok.
*   Certificate level 0: Public key type RSA (3072/128 Bits/secBits), signed using sha256WithRSAEncryption
*   Certificate level 1: Public key type RSA (3072/128 Bits/secBits), signed using sha256WithRSAEncryption
* using HTTP/1.x
> GET / HTTP/1.1
> Host: localhost:9443
> User-Agent: curl/8.5.0
> Accept: */*
> 
* TLSv1.3 (IN), TLS handshake, Newsession Ticket (4):
* TLSv1.3 (IN), TLS handshake, Newsession Ticket (4):
* old SSL session ID is stale, removing
< HTTP/1.1 200 OK
< Date: Fri, 04 Dec 2026 13:14:32 GMT
< Server: Apache
< Last-Modified: Wed, 02 Dec 2026 11:22:33 GMT
< ETag: "d7-661a4dbf41040"
< Accept-Ranges: bytes
< Content-Length: 215
< Content-Type: text/html; charset=UTF-8
< 
<!doctype html>
<html lang="pl"><meta charset="utf-8"><title>Laboratorium 9 - mTLS</title>
<h1>Strefa mTLS</h1>
<p>Fikcyjny raport: dostęp tylko z certyfikatem klienta wystawionym przez CA laboratorium.</p></html>
* Connection #0 to host localhost left intact
```

artur@below:~/zadanie 9/pliki-dla-studentow$ curl -v --cacert ./pki/ca.crt   --cert ./pki/obce/klient-obcy.crt   --key ./pki/obce/klient-obcy.key   https://localhost:9443/
```
* Host localhost:9443 was resolved.
* IPv6: ::1
* IPv4: 127.0.0.1
*   Trying [::1]:9443...
* connect to ::1 port 9443 from ::1 port 59842 failed: Connection refused
*   Trying 127.0.0.1:9443...
* Connected to localhost (127.0.0.1) port 9443
* ALPN: curl offers h2,http/1.1
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
*  CAfile: ./pki/ca.crt
*  CApath: /etc/ssl/certs
* TLSv1.3 (IN), TLS handshake, Server hello (2):
* TLSv1.3 (IN), TLS handshake, Encrypted Extensions (8):
* TLSv1.3 (IN), TLS handshake, Request CERT (13):
* TLSv1.3 (IN), TLS handshake, Certificate (11):
* TLSv1.3 (IN), TLS handshake, CERT verify (15):
* TLSv1.3 (IN), TLS handshake, Finished (20):
* TLSv1.3 (OUT), TLS change cipher, Change cipher spec (1):
* TLSv1.3 (OUT), TLS handshake, Certificate (11):
* TLSv1.3 (OUT), TLS handshake, CERT verify (15):
* TLSv1.3 (OUT), TLS handshake, Finished (20):
* SSL connection using TLSv1.3 / TLS_AES_256_GCM_SHA384 / X25519 / RSASSA-PSS
* ALPN: server accepted http/1.1
* Server certificate:
*  subject: C=pl; ST=Some-State; L=war; O=pw; OU=lab; CN=localhost; emailAddress=a@a
*  start date: Dec  3 19:32:53 2026 GMT
*  expire date: Jan  2 19:32:53 2027 GMT
*  subjectAltName: host "localhost" matched cert's "localhost"
*  issuer: CN=Lab9 CA PwAAstud
*  SSL certificate verify ok.
*   Certificate level 0: Public key type RSA (3072/128 Bits/secBits), signed using sha256WithRSAEncryption
*   Certificate level 1: Public key type RSA (3072/128 Bits/secBits), signed using sha256WithRSAEncryption
* using HTTP/1.x
> GET / HTTP/1.1
> Host: localhost:9443
> User-Agent: curl/8.5.0
> Accept: */*
> 
* TLSv1.3 (IN), TLS alert, unknown CA (560):
* OpenSSL SSL_read: OpenSSL/3.0.13: error:0A000418:SSL routines::tlsv1 alert unknown ca, errno 0
* Closing connection
curl: (56) OpenSSL SSL_read: OpenSSL/3.0.13: error:0A000418:SSL routines::tlsv1 alert unknown ca, errno 0
```

Dlaczego poprawny certyfikat klienta potwierdza tożsamość, ale nie musi dawać prawa dostępu do zasobu?\
Dlatego że certyfikat może potwierdzić kim jesteś ale nie mówi komu co serwer udostępnia
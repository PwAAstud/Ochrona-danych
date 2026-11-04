# C1

## 1
```
artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/materialy/
HTTP/1.1 200 OK

artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/materialy/notatka.txt
HTTP/1.1 200 OK

artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/wewnetrzne/
HTTP/1.1 200 OK

artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/wewnetrzne/plan.txt
HTTP/1.1 200 OK

```

## 2
```
artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/materialy
HTTP/1.1 301 Moved Permanently

artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/materialy/notatka.txt
HTTP/1.1 200 OK
```

## 3
```
artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/wewnetrzne
HTTP/1.1 403 Forbidden

artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/wewnetrzne/plan.txt
HTTP/1.1 403 Forbidden
```

## 4
```
web-1  | 172.18.0.1 - - [04/Nov/2026:11:36:48 +0000] "GET /wewnetrzne/ HTTP/1.1" 403 239
web-1  | 172.18.0.1 - - [04/Nov/2026:11:36:59 +0000] "GET /wewnetrzne HTTP/1.1" 403 239
web-1  | 172.18.0.1 - - [04/Nov/2026:11:37:37 +0000] "GET /wewnetrzne/plan.txt HTTP/1.1" 403 239
```

## 

| adres | przed | po |
|---|-------|----|
| 127.0.0.1:8080/materialy/ | 200 | 301 |
| 127.0.0.1:8080/materialy/notatka.txt | 200 | 200 |
| 127.0.0.1:8080/wewnetrzne | 200 | 403 |
| 127.0.0.1:8080/wewnetrzne/plan.txt | 200 | 403 |

Zdjęcie z listowania pozbywa się tylko jednego pliku/folderu ale nie jego pod katalogów, oraz zwraca inny błąd
Natomiast plokada dostępu plokuje równiesz pod katalogi

# C2

```
artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/panel/raport.txt
HTTP/1.1 401 Unauthorized
Date: Wed, 04 Nov 2026 12:03:14 GMT
Server: Apache
WWW-Authenticate: Basic realm="Laboratorium 5"

artur@below:~/pliki-dla-studentow$ curl -i -u student 127.0.0.1:8080/panel/raport.txt
Enter host password for user 'student':
HTTP/1.1 401 Unauthorized

artur@below:~/pliki-dla-studentow$ curl -i -u student 127.0.0.1:8080/panel/raport.txt
Enter host password for user 'student':
HTTP/1.1 200 OK

artur@below:~/pliki-dla-studentow$ curl -i 127.0.0.1:8080/
HTTP/1.1 200 OK

artur@below:~/pliki-dla-studentow$ curl -v -u student 127.0.0.1:8080/panel/raport.txt
Enter host password for user 'student':
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
* Server auth using Basic with user 'student'
> GET /panel/raport.txt HTTP/1.1
> Host: 127.0.0.1:8080
> Authorization: Basic c3R1ZGVudDpzdHVk
```

W czasie logowania login i hasło są przesyłane jago Base64 co nie jest szyfrowaniem

# C3
```
artur@below:~/pliki-dla-studentow$ ll ./cgi-bin/
total 16
drwxr-xr-x 2 artur artur 4096 Nov  4 13:11 ./
drwxr-xr-x 7 artur artur 4096 Nov  4 12:25 ../
-rw-r--r-- 1 artur artur    1 Nov  3 15:59 .gitkeep
-rw-r--r-- 1 artur artur  379 Nov  4 13:22 uprawnienia.cgi
artur@below:~/pliki-dla-studentow$ sudo docker compose exec web ls -ln /lab-data/
total 8
-rw-r-----    1 0        2               48 Nov  3 14:59 ogolny.txt
-rw-------    1 0        2               61 Nov  3 14:59 poufny.txt

artur@below:~/pliki-dla-studentow$ curl 127.0.0.1:8080/cgi-bin/uprawnienia.cgi
:)
UID: 2
GID: 2

/lab-data/ogolny.txt
LAB05: dokument dostepny dla grupy procesu WWW.

artur@below:~/pliki-dla-studentow$ curl 127.0.0.1:8080/cgi-bin/uprawnienia.cgi
401 Unauthorized

artur@below:~/pliki-dla-studentow$ curl -u student 127.0.0.1:8080/cgi-bin/uprawnienia.cgi
Enter host password for user 'student':
:)
UID: 2
GID: 2

/lab-data/ogolny.txt
LAB05: dokument dostepny dla grupy procesu WWW.


/lab-data/poufny.txt
[Errno 13] Permission denied: '/lab-data/poufny.txt
```

Logowanie basic daje tylko dostęp do sasobów server ale nie zmienia uprawnień
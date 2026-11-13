# C1

Aby był kolor tła czerwony
http://127.0.0.1:8080/szukaj?q=%3Cbody%20style=%22background-color:red%22%3E

```python
@app.route("/szukaj")
def szukaj():
    fraza = request.args.get("q", "")
    fraza = escape(fraza) # << to zapobiega aby argument nie był traktowany jako elemnt html
    html = "<!doctype html><meta charset='utf-8'><title>Szukaj</title>"
    html += "<h1>Wyniki wyszukiwania dla: " + fraza + "</h1><ul>" # << tutaj dodajemy elemnt bezpośredio do html co pozwala na dodawanie zwoich znaczników
    for autor, tresc in WPISY:
        if fraza.lower() in tresc.lower():
            html += "<li>" + escape(autor) + ": " + escape(tresc) + "</li>"
    return html + "</ul><p><a href='/'>Powrót</a></p>" 
```

Kodowanie wyjścia jest lepsze poniewasz pozwala aby dane były interpretowane tylko jako tekst w przeciwieństwie to usuwania słów kluczowych co może zniekształcić dane wejściowe

# C2

# C3

| | przed naprawą | po naprawe |
|--|--|--|
| odbicie | kod podany w nagłówku się wykonuje | kod się nie wykonuje
| DOM | element html są interpretowane | nie sią interpretowane |
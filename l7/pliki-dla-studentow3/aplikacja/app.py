"""Sejf sekretow i kalkulator - celowo podatna aplikacja do laboratorium 7.

Uruchamiaj wylacznie lokalnie, w kontenerze z pakietu. Dane sa fikcyjne.
"""
import sqlite3

from flask import Flask, render_template, request
import logging

app = Flask(__name__)
BAZA = "file:/dane/sekrety.db?mode=ro"

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/sekret")
def sekret():
    klucz = request.args.get("klucz", "")
    # zapytanie = "SELECT wlasciciel, sekret FROM sekrety WHERE klucz = '" + klucz + "'"
    zapytanie = "SELECT wlasciciel, sekret FROM sekrety WHERE klucz = ?"
    wiersze, blad = [], None
    try:
        with sqlite3.connect(BAZA, uri=True) as db:
            wiersze = db.execute(zapytanie, (klucz,)).fetchall()
    except sqlite3.Error as exc:
        blad = f"{type(exc).__name__}: {exc}"
        #app.logger.exception(blad)
    return render_template("sekret.html", klucz=klucz, zapytanie=zapytanie, wiersze=wiersze, blad=blad)


@app.route("/kalkulator")
def kalkulator():
    wyrazenie = request.args.get("wyrazenie", "")
    wynik = None
    if wyrazenie:
        try:
            wynik = eval(wyrazenie)
            znak = ''
            i = -1
            if (i := wyrazenie.find("+")) != -1: znak = '+'
            elif(i := wyrazenie.find("-")) != -1: znak = '-'
            elif(i := wyrazenie.find("*")) != -1: znak = '*'
            elif(i := wyrazenie.find("/")) != -1: znak = '/'
            if(i != -1):
                n1, n2 = wyrazenie[:i], wyrazenie[i+1:]
                n1 = float(n1.strip())
                n2 = float(n2.strip())
                if(znak=="+"): wynik=n1+n2
                elif(znak=="-"): wynik=n1-n2
                elif(znak=="*"): wynik=n1*n2
                elif(znak=="/"): wynik=n1/n2
            else: 
                pass
        except Exception as exc:
            wynik = f"Błąd: {exc}"
    return render_template("kalkulator.html", wyrazenie=wyrazenie, wynik=wynik)





if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

# Abkühlungslabor

Eine kleine Python-Anwendung für den Workshop zu Git, GitHub und Streamlit. Mit vier Reglern erkunden Sie die Temperaturentwicklung eines Getränks. Das Beispiel benötigt keine hochgeladenen Daten oder Zugangsschlüssel.
Technischer Probelauf erfolgreich begonnen.
Technischer Probelauf erfolgreich abgeschlossen.

## Starten unter Windows

Voraussetzung: Python 3.12 und Git. Im Projektordner in PowerShell:

~~~powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
~~~

Die ausgegebene lokale Adresse im Browser öffnen. Mit Strg+C im Terminal beenden. Eine Aktivierung der Umgebung ist bei diesen Befehlen nicht erforderlich.

## Starten unter macOS und Linux

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
~~~

## Dateien

- app.py: Oberfläche im Browser und Aufruf der Berechnung.
- modell.py: Berechnung mit der Python-Standardbibliothek.
- requirements.txt: benötigtes Paket.
- .gitignore: lokal bleibende Dateien.

## Modell

Für jede volle Minute von 0 bis zur gewählten Dauer wird T(t) = U + (S − U) · exp(−k · t) berechnet. Die Rate k hat die Einheit 1/min. Bei S < U ergibt sich Erwärmung, bei S = U bleibt die Temperatur konstant. Die Berechnung ist eine vereinfachte Simulation.

## Bereitstellung

In Streamlit Community Cloud dieses Repository, den Branch main und app.py auswählen. Python 3.12 in den erweiterten Einstellungen einstellen. Die Abhängigkeiten werden aus requirements.txt installiert.

## Unser Projekt

Diese Angaben im Workshop vervollständigen:

- Team: noch einzutragen
- Ergänzte Funktionen: noch einzutragen
- Öffentliche App-Adresse: nach der Bereitstellung eintragen
- Ein manuell geprüfter Fall mit erwarteter und beobachteter Ausgabe: noch einzutragen

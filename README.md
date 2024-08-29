# Seibert_Ziegler
- Das Programm wird gestartet indem man Controller.py ausführt.

- Es gibt eine open source fahrstuhlmusik und slider, der personen und aufzüge schneller macht (unten im canvas)

- in der config kann man einstellen, wieviele stockwerke und aufzüge es gibt und wie groß alles ist im canvas. Penthouse und Bunker sind nicht fertig, nicht auf true stellen.

- kommunizierte strategie wurde noch nicht zuende implementiert, "alle": alle stockwerke anfahren hintereinander, "random" zufälliges stockwerk, demokratisch: die personen stimmen über das nächste stockwerk ab. Wenn Keine personen einsteigen, fahren alle Aufzüge zum stockwerk mit den meisten personen. Kommuniziert: die Aufzüge blockieren anzufahrende Stockwerke.

- Personen haben je nach gewicht verschiedene breiten. Farben sind zufällig. VIP-Personen werden in zukunft gelb implementiert.

- die Knöpfe sind nur for show, personen die nach oben wollen drücken oben und analog unten. die strategie bestimmt wohin gefahren wird.

- es werden barplots und histogramme der statistiken mit unterschiedlicher strategie gezeichnet.
"""Abkühlungsmodell ohne Abhängigkeit von der Benutzeroberfläche."""

from math import exp, isfinite


def temperaturverlauf(start: float, umgebung: float, rate: float, minuten: int) -> list[float]:
    """Temperatur für jede volle Minute einschließlich Minute 0.

    T(t) = umgebung + (start - umgebung) * exp(-rate * t)
    rate wird in 1/min angegeben. Das Modell gilt auch für Erwärmung.
    """
    if not all(isfinite(wert) for wert in (start, umgebung, rate)):
        raise ValueError("Temperaturen und Rate müssen endliche Zahlen sein.")
    if rate < 0:
        raise ValueError("Die Rate darf nicht negativ sein.")
    if isinstance(minuten, bool) or not isinstance(minuten, int) or minuten < 0:
        raise ValueError("Die Dauer muss eine nichtnegative ganze Zahl sein.")
    return [umgebung + (start - umgebung) * exp(-rate * t) for t in range(minuten + 1)]

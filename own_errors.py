"""Eigene Fehler definieren und handhaben – Kurzreferenz mit Code.

Dieses File ist nur zum Lernen gedacht (nicht Teil der Prüfungsabgabe).
"""


# =============================================================================
# 1. Eingebaute Exceptions werfen (raise)
# =============================================================================
# Python bringt viele fertige Fehlertypen mit. Im Webshop-Projekt brauchst du:
#   - ValueError      → ungültiger Wert (z.B. negativer Preis, Menge < 1)
#   - OverflowError   → Limit überschritten (z.B. mehr als 5 Positionen)
#   - IndexError      → ungültiger Listenindex

def beispiel_valueerror():
    preis = -5.0
    if preis < 0:
        raise ValueError  # ohne Nachricht – reicht für die Tests


def beispiel_valueerror_mit_nachricht():
    menge = 0
    if menge < 1:
        raise ValueError("Menge muss mindestens 1 sein")


def beispiel_overflowerror():
    MAX = 5
    aktuell = 5
    if aktuell >= MAX:
        raise OverflowError


def beispiel_indexerror(positionen: list, index: int):
    if index < 0 or index >= len(positionen):
        raise IndexError
    return positionen[index]


# =============================================================================
# 2. Eigene Exception-Klasse definieren
# =============================================================================
# Eigene Fehler erben fast immer von Exception (oder von einer spezifischeren
# Basisklasse wie ValueError).

class UngueltigerPreisError(ValueError):
    """Preis ist negativ oder kein gültiger Zahlenwert."""

    def __init__(self, preis: float):
        self.preis = preis
        super().__init__(f"Ungültiger Preis: {preis}")


class ZuVielePositionenError(OverflowError):
    """Bestellung hat bereits die maximale Anzahl Positionen."""

    def __init__(self, max_positionen: int):
        self.max_positionen = max_positionen
        super().__init__(f"Maximal {max_positionen} Positionen erlaubt")


class BestellungLeerError(Exception):
    """Es gibt keine Positionen in der Bestellung."""
    pass  # keine extra Logik nötig


# Verwendung:
def produkt_mit_eigenem_fehler(name: str, preis: float):
    if preis < 0:
        raise UngueltigerPreisError(preis)
    return {"name": name, "preis": preis}


# =============================================================================
# 3. Fehler abfangen und behandeln (try / except / else / finally)
# =============================================================================

def sicher_position_holen(positionen: list, index: int):
    try:
        return positionen[index]
    except IndexError:
        print(f"Index {index} existiert nicht – gebe None zurück")
        return None


def bestellung_verarbeiten(positionen: list, index: int):
    try:
        position = positionen[index]
    except IndexError as fehler:
        # `fehler` ist das Exception-Objekt
        print(f"Fehler beim Holen: {fehler}")
        return
    else:
        # läuft nur, wenn KEIN Fehler aufgetreten ist
        print(f"Position gefunden: {position}")
    finally:
        # läuft IMMER (auch nach return oder except)
        print("Verarbeitung beendet")


def mehrere_fehlertypen_abfangen(menge: int, index: int, liste: list):
    try:
        if menge < 1:
            raise ValueError
        return liste[index]
    except ValueError:
        print("Ungültige Menge")
    except IndexError:
        print("Ungültiger Index")
    except Exception as allgemein:
        # fängt alle anderen Fehler – nur als letzter Ausweg!
        print(f"Unerwarteter Fehler: {allgemein}")


# =============================================================================
# 4. Fehler weitergeben (re-raise)
# =============================================================================

def aussen_aufruf():
    try:
        produkt_mit_eigenem_fehler("Buch", -10)
    except UngueltigerPreisError:
        print("Hier behandeln wir den Fehler lokal")
        # Oder weitergeben:
        # raise   → wirft denselben Fehler nochmals


# =============================================================================
# 5. Fehler in Tests prüfen (pytest)
# =============================================================================
# So testest du im Webshop-Projekt, ob der richtige Fehler kommt:

"""
import pytest
from webshop import Produkt, Bestellung, Bestellposition, DigitalesProdukt

def test_negativer_preis():
    with pytest.raises(ValueError):
        Produkt("Buch", -1.0)

def test_zu_viele_positionen():
    b = Bestellung(kunde=None)
    p = Bestellposition(DigitalesProdukt("X", 10.0, 1.0), 1)
    for _ in range(5):
        b.position_hinzufuegen(p)
    with pytest.raises(OverflowError):
        b.position_hinzufuegen(p)

def test_eigener_fehler():
    with pytest.raises(UngueltigerPreisError) as info:
        produkt_mit_eigenem_fehler("Buch", -5)
    assert info.value.preis == -5
"""


# =============================================================================
# 6. Wann welchen Fehlertyp?
# =============================================================================
#
# Eingebaute Exceptions (für die Prüfung wichtig):
#   ValueError     → Wert ist vom Typ her ok, aber inhaltlich ungültig
#   IndexError     → Listenindex ausserhalb des gültigen Bereichs
#   OverflowError  → numerisches Limit überschritten (hier: Anzahl-Limit)
#   TypeError      → falscher Datentyp übergeben
#   KeyError       → Dictionary-Schlüssel existiert nicht
#
# Eigene Exceptions:
#   - Wenn du spezifischere Fehler brauchst als die eingebauten
#   - Wenn du extra Infos mitspeichern willst (z.B. preis, max_positionen)
#   - Für die M320-Prüfung: meist reichen die eingebauten Typen!
#
# Faustregel:
#   raise Fehlertyp        → wenn die Tests genau diesen Typ erwarten
#   raise Fehlertyp("msg") → wenn du eine lesbare Fehlermeldung willst


# =============================================================================
# 7. Demo – direkt ausführen: python own_errors.py
# =============================================================================

if __name__ == "__main__":
    print("=== Demo: eingebaute Fehler ===")
    try:
        beispiel_valueerror()
    except ValueError:
        print("ValueError abgefangen")

    print("\n=== Demo: eigene Fehler ===")
    try:
        produkt_mit_eigenem_fehler("Laptop", -99)
    except UngueltigerPreisError as e:
        print(f"Eigener Fehler: {e}")
        print(f"Gespeicherter Preis: {e.preis}")

    print("\n=== Demo: try/except/else/finally ===")
    bestellung_verarbeiten(["A", "B", "C"], 1)

    print("\n=== Demo: sicher_position_holen ===")
    ergebnis = sicher_position_holen(["Pos1", "Pos2"], 99)
    print(f"Ergebnis: {ergebnis}")

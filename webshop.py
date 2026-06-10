"""Webshop-Bestellverwaltung – M320 Übungsprüfung.

Implementiere die Klassen gemäss UML und Aufgabenstellung (README.md).
Ersetze jeweils `raise NotImplementedError` durch deine Lösung.
"""


class Produkt:
    """Ein verkäufliches Produkt mit Name und Preis."""

    def __init__(self, name: str, preis: float):
        raise NotImplementedError

    def versandkosten(self) -> float:
        raise NotImplementedError

    def beschreibung(self) -> str:
        raise NotImplementedError


class PhysischesProdukt(Produkt):
    """Physisches Produkt mit gewichtsabhängigem Versand (gewicht * 2.0)."""

    def __init__(self, name: str, preis: float, gewicht: float):
        raise NotImplementedError

    def versandkosten(self) -> float:
        raise NotImplementedError

    def beschreibung(self) -> str:
        raise NotImplementedError


class DigitalesProdukt(Produkt):
    """Digitales Produkt ohne Versandkosten."""

    def __init__(self, name: str, preis: float, dateigroesse: float):
        raise NotImplementedError

    def versandkosten(self) -> float:
        raise NotImplementedError

    def beschreibung(self) -> str:
        raise NotImplementedError


class Bestellposition:
    """Eine Position einer Bestellung: ein Produkt mit Menge (>= 1)."""

    def __init__(self, produkt: "Produkt", menge: int):
        raise NotImplementedError

    def zwischensumme(self) -> float:
        raise NotImplementedError

    def versandkosten(self) -> float:
        raise NotImplementedError


class Bestellung:
    """Eine Bestellung eines Kunden mit bis zu 5 Positionen."""

    MAX_POSITIONEN = 5

    def __init__(self, kunde):
        raise NotImplementedError

    def position_hinzufuegen(self, position: "Bestellposition") -> None:
        raise NotImplementedError

    def anzahl_positionen(self) -> int:
        raise NotImplementedError

    def position_holen(self, index: int) -> "Bestellposition":
        raise NotImplementedError

    def gesamtbetrag(self) -> float:
        raise NotImplementedError

    def bestellung_anzeigen(self) -> None:
        raise NotImplementedError


class Kunde:
    """Ein Kunde mit bis zu 10 Bestellungen."""

    MAX_BESTELLUNGEN = 10

    def __init__(self, name: str, email: str):
        raise NotImplementedError

    def bestellung_hinzufuegen(self, bestellung: "Bestellung") -> None:
        raise NotImplementedError

    def anzahl_bestellungen(self) -> int:
        raise NotImplementedError

    def kunde_anzeigen(self) -> None:
        raise NotImplementedError

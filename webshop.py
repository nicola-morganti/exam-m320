"""Webshop-Bestellverwaltung – M320 Übungsprüfung.

Implementiere die Klassen gemäss UML und Aufgabenstellung (README.md).
Ersetze jeweils `raise NotImplementedError` durch deine Lösung.
"""


class Produkt:
    """Ein verkäufliches Produkt mit Name und Preis."""

    def __init__(self, name: str, preis: float):
        if preis < 0:
            raise ValueError
        self.name = name
        self.preis = preis

    def versandkosten(self) -> float:
        return 0.0

    def beschreibung(self) -> str:
        return f"{self.name} (CHF {self.preis:.2f})"


class PhysischesProdukt(Produkt):
    """Physisches Produkt mit gewichtsabhängigem Versand (gewicht * 2.0)."""

    def __init__(self, name: str, preis: float, gewicht: float):
        super().__init__(name, preis)
        self.gewicht = gewicht

    def versandkosten(self) -> float:
        return self.gewicht * 2.0

    def beschreibung(self) -> str:
        return f"{self.name} (CHF {self.preis:.2f}, {self.gewicht} kg)"


class DigitalesProdukt(Produkt):
    """Digitales Produkt ohne Versandkosten."""

    def __init__(self, name: str, preis: float, dateigroesse: float):
        super().__init__(name, preis)
        self.dateigroesse = dateigroesse

    def versandkosten(self) -> float:
        return 0.0

    def beschreibung(self) -> str:
        return f"{self.name} (CHF {self.preis:.2f}, {self.dateigroesse} MB)"


class Bestellposition:
    """Eine Position einer Bestellung: ein Produkt mit Menge (>= 1)."""

    def __init__(self, produkt: "Produkt", menge: int):
        if menge < 1:
            raise ValueError
        self.produkt = produkt
        self.menge = menge

    def zwischensumme(self) -> float:
        return self.produkt.preis * self.menge

    def versandkosten(self) -> float:
        return self.produkt.versandkosten() * self.menge


class Bestellung:
    """Eine Bestellung eines Kunden mit bis zu 5 Positionen."""

    MAX_POSITIONEN = 5

    def __init__(self, kunde):
        self.kunde = kunde
        self.positionen: list["Bestellposition"] = []

    def position_hinzufuegen(self, position: "Bestellposition") -> None:
        if len(self.positionen) >= self.MAX_POSITIONEN:
            raise OverflowError
        self.positionen.append(position)

    def anzahl_positionen(self) -> int:
        return len(self.positionen)

    def position_holen(self, index: int) -> "Bestellposition":
        if index < 0 or index >= len(self.positionen):
            raise IndexError
        return self.positionen[index]

    def gesamtbetrag(self) -> float:
        return sum(p.zwischensumme() + p.versandkosten() for p in self.positionen)

    def bestellung_anzeigen(self) -> None:
        for position in self.positionen:
            print(
                f"  - {position.produkt.name} x{position.menge}   "
                f"CHF {position.zwischensumme():.2f}   "
                f"Versand CHF {position.versandkosten():.2f}"
            )
        print(f"  Total: CHF {self.gesamtbetrag():.2f}")


class Kunde:
    """Ein Kunde mit bis zu 10 Bestellungen."""

    MAX_BESTELLUNGEN = 10

    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email
        self.bestellungen: list["Bestellung"] = []

    def bestellung_hinzufuegen(self, bestellung: "Bestellung") -> None:
        if len(self.bestellungen) >= self.MAX_BESTELLUNGEN:
            raise OverflowError
        bestellung.kunde = self
        self.bestellungen.append(bestellung)

    def anzahl_bestellungen(self) -> int:
        return len(self.bestellungen)

    def kunde_anzeigen(self) -> None:
        print(f"Kunde: {self.name} ({self.email})")
        for i, bestellung in enumerate(self.bestellungen, start=1):
            print(f"Bestellung #{i}")
            bestellung.bestellung_anzeigen()

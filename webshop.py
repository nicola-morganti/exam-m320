"""Webshop-Bestellverwaltung – M320 Übungsprüfung.

Klassen für Kunden, Bestellungen, Positionen und Produkte.
Physische und digitale Produkte unterscheiden sich bei den Versandkosten.
"""


# =============================================================================
# PRODUKTE – Basisklasse und zwei Spezialisierungen (Vererbung)
# =============================================================================

class Produkt:
    """Basisklasse für alle verkäuflichen Artikel (Name + Preis)."""

    def __init__(self, name: str, preis: float):
        # Negativer Preis ist ungültig → ValueError werfen
        if preis < 0:
            raise ValueError
        self.name = name
        self.preis = preis

    def versandkosten(self) -> float:
        # Standard-Produkt hat keinen Versand
        return 0.0

    def beschreibung(self) -> str:
        # Lesbarer Text für Ausgabe und Anzeige
        return f"{self.name} (CHF {self.preis:.2f})"


class PhysischesProdukt(Produkt):
    """Erbt von Produkt – zusätzlich Gewicht, Versand kostet extra."""

    def __init__(self, name: str, preis: float, gewicht: float):
        # super() ruft den Konstruktor der Elternklasse auf (name + preis)
        super().__init__(name, preis)
        self.gewicht = gewicht

    def versandkosten(self) -> float:
        # Überschreibt die Basismethode: Versand = Gewicht × 2.0 CHF/kg
        return self.gewicht * 2.0

    def beschreibung(self) -> str:
        # Überschreibt die Basismethode: Text inkl. Gewicht
        return f"{self.name} (CHF {self.preis:.2f}, {self.gewicht} kg)"


class DigitalesProdukt(Produkt):
    """Erbt von Produkt – Download, kein physischer Versand."""

    def __init__(self, name: str, preis: float, dateigroesse: float):
        super().__init__(name, preis)
        self.dateigroesse = dateigroesse

    def versandkosten(self) -> float:
        # Digital = kein Versand (explizit 0.0, auch wenn Basis schon 0 ist)
        return 0.0

    def beschreibung(self) -> str:
        return f"{self.name} (CHF {self.preis:.2f}, {self.dateigroesse} MB)"


# =============================================================================
# BESTELLPOSITION – verknüpft ein Produkt mit einer Menge
# =============================================================================

class Bestellposition:
    """Eine Zeile in einer Bestellung: z.B. «2× E-Book»."""

    def __init__(self, produkt: "Produkt", menge: int):
        # Menge muss mindestens 1 sein
        if menge < 1:
            raise ValueError
        self.produkt = produkt
        self.menge = menge

    def zwischensumme(self) -> float:
        # Preis des Produkts × wie oft es bestellt wurde
        return self.produkt.preis * self.menge

    def versandkosten(self) -> float:
        # Versand pro Stück vom Produkt holen, dann mit Menge multiplizieren
        return self.produkt.versandkosten() * self.menge


# =============================================================================
# BESTELLUNG – sammelt bis zu MAX_POSITIONEN Bestellpositionen
# =============================================================================

class Bestellung:
    """Gehört zu einem Kunden; enthält mehrere Bestellpositionen."""

    MAX_POSITIONEN = 5  # Klassenkonstante – gilt für alle Bestellungen

    def __init__(self, kunde):
        self.kunde = kunde
        # Leere Liste am Anfang – Positionen kommen per position_hinzufuegen()
        self.positionen: list["Bestellposition"] = []

    def position_hinzufuegen(self, position: "Bestellposition") -> None:
        # Schon 5 Positionen? → Limit erreicht, OverflowError
        if len(self.positionen) >= self.MAX_POSITIONEN:
            raise OverflowError
        self.positionen.append(position)

    def anzahl_positionen(self) -> int:
        return len(self.positionen)

    def position_holen(self, index: int) -> "Bestellposition":
        # Index ausserhalb der Liste (negativ oder zu gross) → IndexError
        if index < 0 or index >= len(self.positionen):
            raise IndexError
        return self.positionen[index]

    def gesamtbetrag(self) -> float:
        # Pro Position: Warenwert + Versand, dann alles zusammenzählen
        return sum(p.zwischensumme() + p.versandkosten() for p in self.positionen)

    def bestellung_anzeigen(self) -> None:
        # Jede Position ausgeben, am Ende den Gesamtbetrag
        for position in self.positionen:
            print(
                f"  - {position.produkt.name} x{position.menge}   "
                f"CHF {position.zwischensumme():.2f}   "
                f"Versand CHF {position.versandkosten():.2f}"
            )
        print(f"  Total: CHF {self.gesamtbetrag():.2f}")


# =============================================================================
# KUNDE – verwaltet bis zu MAX_BESTELLUNGEN Bestellungen
# =============================================================================

class Kunde:
    """Ein Kunde mit Name, E-Mail und einer Liste von Bestellungen."""

    MAX_BESTELLUNGEN = 10

    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email
        self.bestellungen: list["Bestellung"] = []

    def bestellung_hinzufuegen(self, bestellung: "Bestellung") -> None:
        if len(self.bestellungen) >= self.MAX_BESTELLUNGEN:
            raise OverflowError
        # Rückreferenz setzen: die Bestellung «weiss», zu welchem Kunden sie gehört
        bestellung.kunde = self
        self.bestellungen.append(bestellung)

    def anzahl_bestellungen(self) -> int:
        return len(self.bestellungen)

    def kunde_anzeigen(self) -> None:
        print(f"Kunde: {self.name} ({self.email})")
        # enumerate(..., start=1) → Bestellung #1, #2, …
        for i, bestellung in enumerate(self.bestellungen, start=1):
            print(f"Bestellung #{i}")
            bestellung.bestellung_anzeigen()

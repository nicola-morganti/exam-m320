"""Demo: erzeugt eine Beispielbestellung und gibt sie aus."""
from webshop import Kunde, Bestellung, Bestellposition, PhysischesProdukt, DigitalesProdukt


def main() -> None:
    kunde = Kunde("Anna Muster", "anna@example.ch")
    bestellung = Bestellung(kunde)
    bestellung.position_hinzufuegen(Bestellposition(PhysischesProdukt("Notebook", 1200.0, 2.0), 1))
    bestellung.position_hinzufuegen(Bestellposition(DigitalesProdukt("E-Book", 20.0, 5.0), 2))
    kunde.bestellung_hinzufuegen(bestellung)
    kunde.kunde_anzeigen()


if __name__ == "__main__":
    main()

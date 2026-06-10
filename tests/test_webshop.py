import webshop
import pytest
from webshop import Produkt
from webshop import PhysischesProdukt, DigitalesProdukt
from webshop import Bestellposition
from webshop import Bestellung
from webshop import Kunde


def test_modul_importierbar():
    assert webshop is not None


def test_produkt_speichert_name_und_preis():
    p = Produkt("Buch", 25.0)
    assert p.name == "Buch"
    assert p.preis == 25.0


def test_produkt_negativer_preis_wirft_valueerror():
    with pytest.raises(ValueError):
        Produkt("Buch", -1.0)


def test_produkt_versandkosten_basis_ist_null():
    assert Produkt("Buch", 25.0).versandkosten() == 0.0


def test_produkt_beschreibung_enthaelt_name_und_preis():
    text = Produkt("Buch", 25.0).beschreibung()
    assert "Buch" in text
    assert "25" in text


def test_physisches_produkt_ist_produkt():
    assert isinstance(PhysischesProdukt("Notebook", 1200.0, 2.0), Produkt)


def test_physisches_produkt_versand_nach_gewicht():
    # Versand = gewicht * 2.0
    assert PhysischesProdukt("Notebook", 1200.0, 2.0).versandkosten() == 4.0


def test_physisches_produkt_beschreibung_enthaelt_gewicht():
    text = PhysischesProdukt("Notebook", 1200.0, 2.0).beschreibung()
    assert "2" in text


def test_digitales_produkt_ist_produkt():
    assert isinstance(DigitalesProdukt("E-Book", 20.0, 5.0), Produkt)


def test_digitales_produkt_kein_versand():
    assert DigitalesProdukt("E-Book", 20.0, 5.0).versandkosten() == 0.0


def test_bestellposition_zwischensumme():
    p = DigitalesProdukt("E-Book", 20.0, 5.0)
    assert Bestellposition(p, 2).zwischensumme() == 40.0


def test_bestellposition_versandkosten_delegiert_und_mal_menge():
    p = PhysischesProdukt("Notebook", 1200.0, 2.0)  # Versand 4.0
    assert Bestellposition(p, 3).versandkosten() == 12.0


def test_bestellposition_menge_unter_eins_wirft_valueerror():
    p = DigitalesProdukt("E-Book", 20.0, 5.0)
    with pytest.raises(ValueError):
        Bestellposition(p, 0)


def _beispiel_position(preis=10.0, menge=1):
    return Bestellposition(DigitalesProdukt("X", preis, 1.0), menge)


def test_bestellung_anzahl_positionen():
    b = Bestellung(kunde=None)
    b.position_hinzufuegen(_beispiel_position())
    b.position_hinzufuegen(_beispiel_position())
    assert b.anzahl_positionen() == 2


def test_bestellung_sechste_position_wirft_overflowerror():
    b = Bestellung(kunde=None)
    for _ in range(5):
        b.position_hinzufuegen(_beispiel_position())
    with pytest.raises(OverflowError):
        b.position_hinzufuegen(_beispiel_position())


def test_bestellung_position_holen_ungueltig_wirft_indexerror():
    b = Bestellung(kunde=None)
    with pytest.raises(IndexError):
        b.position_holen(99)


def test_bestellung_gesamtbetrag_inkl_versand():
    b = Bestellung(kunde=None)
    b.position_hinzufuegen(Bestellposition(PhysischesProdukt("Notebook", 1200.0, 2.0), 1))  # 1200 + Versand 4
    b.position_hinzufuegen(Bestellposition(DigitalesProdukt("E-Book", 20.0, 5.0), 2))        # 40 + Versand 0
    assert b.gesamtbetrag() == 1244.0


def test_kunde_speichert_name_und_email():
    k = Kunde("Anna Muster", "anna@example.ch")
    assert k.name == "Anna Muster"
    assert k.email == "anna@example.ch"


def test_kunde_anzahl_bestellungen():
    k = Kunde("Anna", "a@example.ch")
    k.bestellung_hinzufuegen(Bestellung(kunde=k))
    assert k.anzahl_bestellungen() == 1


def test_kunde_bestellung_rueckreferenz_ist_zweiseitig():
    k = Kunde("Anna", "a@example.ch")
    b = Bestellung(kunde=k)
    k.bestellung_hinzufuegen(b)
    assert b in k.bestellungen          # Kunde -> Bestellung
    assert b.kunde is k                 # Bestellung -> Kunde (Rückreferenz)


def test_kunde_elfte_bestellung_wirft_overflowerror():
    k = Kunde("Anna", "a@example.ch")
    for _ in range(10):
        k.bestellung_hinzufuegen(Bestellung(kunde=k))
    with pytest.raises(OverflowError):
        k.bestellung_hinzufuegen(Bestellung(kunde=k))

# Übungsprüfung M320 – Webshop-Bestellung

Übungsprüfung zum Modul M320 «Objektorientiert Programmieren». Diese Aufgabe dient dem Üben für die richtige Prüfung – gleiches Format, gleiche Bewertung. Sprache: Python.

## Ausgangslage

Ein kleiner Webshop verwaltet **Kunden** und deren **Bestellungen**. Eine Bestellung besteht aus mehreren **Positionen**; jede Position verweist auf ein **Produkt** und hat eine Menge. Produkte gibt es in zwei Arten:

- **Physische Produkte** – mit Versandkosten, die vom Gewicht abhängen.
- **Digitale Produkte** – ohne Versandkosten.

Das Programm berechnet pro Bestellung die Zwischensummen, die Versandkosten und den Gesamtbetrag und gibt eine übersichtliche Bestellübersicht aus.

## Auftrag

Implementiere die sechs Klassen in `webshop.py` **genau** gemäss dem Klassendiagramm und der Methodentabelle unten. Im Template ist das Klassengerüst bereits vorhanden – jede Methode enthält vorerst `raise NotImplementedError`. Ersetze diese Zeilen durch deine Lösung.

Arbeite testgetrieben: Führe `python -m pytest -v` aus und bringe Schritt für Schritt die Tests zum Grünwerden. Wenn alle Tests grün sind, ist die Aufgabe gelöst.

> **Wichtig:** Halte dich **exakt** an die vorgegebenen Klassen- und Methodennamen sowie die Parameter. Die Bewertung erfolgt automatisch über die Tests – ein abweichender Name (z. B. `holePosition` statt `position_holen`) lässt die Tests fehlschlagen.

## Klassendiagramm

```mermaid
classDiagram
    class Kunde {
        - name: str
        - email: str
        - bestellungen: list
        + bestellung_hinzufuegen(bestellung)
        + anzahl_bestellungen() int
        + kunde_anzeigen()
    }
    class Bestellung {
        - kunde: Kunde
        - positionen: list
        + MAX_POSITIONEN = 5
        + position_hinzufuegen(position)
        + anzahl_positionen() int
        + position_holen(index) Bestellposition
        + gesamtbetrag() float
        + bestellung_anzeigen()
    }
    class Bestellposition {
        - menge: int
        - produkt: Produkt
        + zwischensumme() float
        + versandkosten() float
    }
    class Produkt {
        - name: str
        - preis: float
        + versandkosten() float
        + beschreibung() str
    }
    class PhysischesProdukt {
        - gewicht: float
        + versandkosten() float
        + beschreibung() str
    }
    class DigitalesProdukt {
        - dateigroesse: float
        + versandkosten() float
        + beschreibung() str
    }

    Kunde "1" o-- "0..10" Bestellung : hat
    Bestellung --> "1" Kunde : gehoert zu
    Bestellung "1" o-- "0..5" Bestellposition : enthaelt
    Bestellposition --> "1" Produkt : verweist auf
    Produkt <|-- PhysischesProdukt
    Produkt <|-- DigitalesProdukt
```

## Klassen und Methoden im Detail

### `Produkt` (Basisklasse)
| Member | Verhalten |
|---|---|
| `__init__(self, name, preis)` | Speichert `name` und `preis`. Ist `preis` negativ → `ValueError`. |
| `versandkosten(self) -> float` | Basisprodukt: `0.0`. |
| `beschreibung(self) -> str` | Lesbarer Text mit Name und Preis, z. B. `"Buch (CHF 25.00)"`. |

### `PhysischesProdukt(Produkt)`
| Member | Verhalten |
|---|---|
| `__init__(self, name, preis, gewicht)` | Ruft den Basiskonstruktor auf und speichert zusätzlich `gewicht`. |
| `versandkosten(self) -> float` | **Überschreiben:** `gewicht * 2.0`. |
| `beschreibung(self) -> str` | **Überschreiben:** Text inkl. Gewicht. |

### `DigitalesProdukt(Produkt)`
| Member | Verhalten |
|---|---|
| `__init__(self, name, preis, dateigroesse)` | Ruft den Basiskonstruktor auf und speichert zusätzlich `dateigroesse`. |
| `versandkosten(self) -> float` | **Überschreiben:** `0.0` (kein Versand). |
| `beschreibung(self) -> str` | **Überschreiben:** Text inkl. Dateigrösse. |

### `Bestellposition`
| Member | Verhalten |
|---|---|
| `__init__(self, produkt, menge)` | Speichert `produkt` und `menge`. Ist `menge` kleiner als 1 → `ValueError`. |
| `zwischensumme(self) -> float` | `produkt.preis * menge`. |
| `versandkosten(self) -> float` | `produkt.versandkosten() * menge` (delegiert an das Produkt). |

### `Bestellung`
| Member | Verhalten |
|---|---|
| `MAX_POSITIONEN = 5` | Klassenkonstante: maximale Anzahl Positionen. |
| `__init__(self, kunde)` | Speichert die Kundenreferenz, startet mit leerer Positionsliste. |
| `position_hinzufuegen(self, position)` | Fügt eine Position an. Sind bereits 5 vorhanden → `OverflowError`. |
| `anzahl_positionen(self) -> int` | Anzahl der Positionen. |
| `position_holen(self, index) -> Bestellposition` | Liefert die Position an `index`. Ungültiger Index → `IndexError`. |
| `gesamtbetrag(self) -> float` | Summe aller Zwischensummen **plus** Summe aller Versandkosten. |
| `bestellung_anzeigen(self)` | Gibt jede Position (Produkt, Menge, Zwischensumme, Versand) und das Total aus. |

### `Kunde`
| Member | Verhalten |
|---|---|
| `MAX_BESTELLUNGEN = 10` | Klassenkonstante: maximale Anzahl Bestellungen. |
| `__init__(self, name, email)` | Speichert `name` und `email`, startet mit leerer Bestellliste. |
| `bestellung_hinzufuegen(self, bestellung)` | Fügt eine Bestellung an und stellt die Rückreferenz sicher (`bestellung.kunde` zeigt auf diesen Kunden). Sind bereits 10 vorhanden → `OverflowError`. |
| `anzahl_bestellungen(self) -> int` | Anzahl der Bestellungen. |
| `kunde_anzeigen(self)` | Gibt den Kunden und alle seine Bestellungen aus. |

## Erwartete Ausgabe

Für eine Bestellung von Anna Muster mit einem Notebook (physisch, CHF 1200.00, 2 kg) und zwei E-Books (digital, je CHF 20.00) sieht die Ausgabe so aus:

```
Kunde: Anna Muster (anna@example.ch)
Bestellung #1
  - Notebook x1   CHF 1200.00   Versand CHF 4.00
  - E-Book x2   CHF 40.00   Versand CHF 0.00
  Total: CHF 1244.00
```

## Empfohlenes Vorgehen

1. Beginne mit den Klassen ohne Abhängigkeiten: zuerst `Produkt`, dann `PhysischesProdukt` und `DigitalesProdukt`.
2. Danach `Bestellposition`, anschliessend `Bestellung`, zuletzt `Kunde`.
3. Schreibe in jeder Klasse zuerst den Konstruktor, dann die übrigen Methoden.
4. Führe nach jedem Schritt `python -m pytest -v` aus und beobachte, welche Tests grün werden.

## Bewertung

- Die Bewertung erfolgt **automatisch** über die Tests (`pytest`).
- **Jeder Test gibt 1 Punkt** (bestanden = 1, nicht bestanden = 0).
- Achte auf die exakten Namen und das geforderte Fehlerverhalten (`ValueError`, `OverflowError`, `IndexError`).

## Abgabe

1. Nimm den GitHub-Classroom-Link an und klone dein persönliches Repository.
2. Implementiere deine Lösung in `webshop.py`.
3. Prüfe lokal mit `python -m pytest -v`, bis alle Tests grün sind.
4. Gib mit `git add`, `git commit` und `git push` ab. Das automatische Grading läuft beim Push.

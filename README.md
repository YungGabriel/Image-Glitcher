# Image Glitcher

Ein experimentelles Python-Tool zur Erzeugung von Glitch-Art durch Manipulation von Bilddaten auf Bit- und Byte-Ebene. Das Programm ermöglicht es, Bilder durch verschiedene Algorithmen zu verfremden oder zwei Bilder auf unkonventionelle Weise miteinander zu verschmelzen.

## Features

Das Tool bietet verschiedene Glitch-Modi:

1.  **Bit-Flip Glitch:** Invertiert jedes zweite Bit in den Rohdaten des Bildes.
2.  **Every-Third-Position Glitch:** Invertiert die Bytes an jeder dritten Position.
3.  **Continuous Bit Stream Glitch:** Flippt jedes N-te Bit im gesamten Bitstream.
4.  **Bit Deletion Glitch:** Löscht jedes N-te Bit und rekonstruiert ein (kleineres) Bild aus den verbleibenden Daten, was oft zu interessanten Verzerrungen führt.
5.  **Bit-Level Merge:** Verschmilzt zwei Bilder, indem Bits abwechselnd von beiden Quellen genommen werden.
6.  **Pixel Average Merge:** Vermischt zwei Bilder durch Mittelwertbildung der RGB-Werte (Blending).
7.  **RGB Alternation Merge:** Erzeugt ein neues Bild, indem abwechselnd RGB-Kanäle der beiden Quellbilder genutzt werden.

## Voraussetzungen

Dieses Projekt verwendet `virtualenv` zur Paketverwaltung und basiert auf Python 3.9.6.

### Abhängigkeiten

*   **Pillow (PIL):** Für die Bildverarbeitung.

## Installation

1.  Klone das Repository oder kopiere die Dateien in ein lokales Verzeichnis.
2.  Erstelle eine virtuelle Umgebung und aktiviere sie:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # Auf macOS/Linux
    # oder
    .\venv\Scripts\activate  # Auf Windows
    ```
3.  Installiere die benötigten Pakete:
    ```bash
    pip install -r requirements.txt
    ```

## Nutzung

Starte die Hauptanwendung über das Terminal:

```bash
python main.py
```

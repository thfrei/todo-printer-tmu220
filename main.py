from escpos.printer import Network

p = Network("192.168.1.191", profile="TM-U220") #Printer IP Address

# Druckdichte erhöhen (0-8, wobei 8 am dunkelsten ist)
# Dies hilft bei schwachem Druck
p.set(density=8, width=2, height=2)

# Text drucken
# Farbauswahl (nur für zweifarbige Drucker)
# \x1b\x72\x00 wählt die erste Farbe (normalerweise schwarz)
# \x1b\x72\x01 wählt die zweite Farbe (normalerweise rot)

# In schwarz drucken
p._raw(b'\x1b\x72\x00')
p.text("hallo schwarz\n")

# In rot drucken
p._raw(b'\x1b\x72\x01')
p.text("hallo rot\n")

# Zurück zu schwarz wechseln für nachfolgende Drucke
p._raw(b'\x1b\x72\x00')
p.text("\n\n\n\n")
p.text("========= Partial cut =======")
# Mehrere Zeilen Vorschub vor dem Schneiden
p.text("\n\n\n\n")

# --- Papierschnitt ---
# Das 'b' vor dem String erzeugt ein "bytes literal". Drucker erwarten rohe Bytes, keine Text-Strings.
# Jeder \x-Code repräsentiert ein einzelnes Byte in hexadezimaler Schreibweise.
# ESC/POS Schnitt-Befehl (GS V m):
# \x1D = GS (Group Separator) - Startet den Befehl
# \x56 = 'V' - Das Kommando für "cut paper"
# \x00 oder \x01 = Der Parameter 'm' für den Schnitt-Modus:
#   \x00 -> Partial Cut (teilweiser Schnitt, Papier bleibt an einer kleinen Stelle verbunden)
#   \x01 -> Full Cut (vollständiger Schnitt)
# Wählen Sie eine der beiden folgenden Zeilen aus:
# p._raw(b'\x1D\x56\x00')  # PARTIAL CUT
# p._raw(b'\x1D\x56\x01')  # FULL CUT
# p._raw(b'\x1D\x56')  # FULL CUT
p._raw(b'\x1D\x56\x42\x00')

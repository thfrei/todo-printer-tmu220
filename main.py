from escpos.printer import Network
# https://download4.epson.biz/sec_pubs/pos/reference_en/escpos/tmu220.html
p = Network("192.168.1.191", profile="TM-U220") #Printer IP Address

# --- Druckdichte auf das Maximum setzen ---
# Der python-escpos Befehl `p.set(density=...)` ist eine Abstraktion und
# funktioniert bei Nadeldruckern oft nicht wie erwartet.
# Der eigentliche ESC/POS-Befehl für die höchste Dichte bei einem
# Nadeldrucker wie dem TM-U220 ist das Aktivieren des "Double-Strike"-Modus.
# Dabei wird jede Zeile zweimal gedruckt, was das Schriftbild kräftiger macht.
#
# Befehl: ESC G n
# \x1b = ESC
# \x47 = 'G'
# \x01 = n=1 (Double-strike ON)
# \x00 = n=0 (Double-strike OFF)
p._raw(b'\x1b\x47\x01') # Double-strike Modus aktivieren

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
# Smiley drucken
# Die Zeichen :-) sind Teil des Standard-ASCII-Satzes, der in der
# Codepage CP437 des Druckers TM-U220 enthalten ist, wie in der
# 'POS Printer Database.htm' ersichtlich.
p.set(align='center')
p.text(":-)\n")
p.set(align='left')

# # Farbe auf Rot setzen
# p._raw(b'\x1b\x72\x01')
# # Invers-Modus aktivieren
# p.set(invert=True)
# p.text(" Markierter Text ")
# # Invers-Modus deaktivieren
# p.set(invert=False)
# Farbe zurück auf Schwarz setzen
p._raw(b'\x1b\x72\x00');
p.text("\n");

# --- Box-Zeichnung mit korrekter Zeilenhöhe ---
# --- Box-Zeichnung mit korrekter Zeilenhöhe ---
# Um die Box-Zeichen korrekt zu verbinden, müssen wir den Zeilenabstand
# an die Höhe der Zeichen anpassen. Ein Wert von 19 "dots" passt
# für die Standard-Schriftgröße, um die Lücke zu entfernen.
# ESC/POS Befehle:
# \x1b\x33\x13 -> Setzt den Zeilenabstand auf 19 dots (hex 13 = dez 19)
p._raw(b'\x1b\x33\x13') # Zeilenabstand auf 19 dots setzen
p.text("╔═════════════╗\n")
p.text("║  TODO  x13  ║\n")
p.text("╚═════════════╝\n")
p._raw(b'\x1b\x32')      # Zeilenabstand zurücksetzen

p.text("\n");
p.text("\n");
p.text("════════════\n");
# https://mike42.me/escpos-printer-db/#encodings/CP437
p.text("TestPage für Charset CP437:\n");
p.text("ÇüéâäàåçêëèïîìÄÅ\n");
p.text("ÉæÆôöòûùÿÖÜ¢£¥₧ƒ\n");
p.text("áíóúñÑªº¿⌐¬½¼¡«»\n");
p.text("░▒▓│┤╡╢╖╕╣║╗╝╜╛┐\n");
p.text("└┴┬├─┼╞╟╚╔╩╦╠═╬╧\n");
p.text("╨╤╥╙╘╒╓╫╪┘┌█▄▌▐▀\n");
p.text("αßΓπΣσµτΦΘΩδ∞φε∩\n");
p.text("≡±≥≤⌠⌡÷≈°∙·√ⁿ²■ \n");


p.text("\n\n");
p.text("════════════\n");
p.text("Row Test - MaxLength (33 chars):\n");
p.text("0123456789012345678901234567890ab\n");
p.text("\n\n");
p.text("════════════\n");
p.text("Row Test - Double print:\n");
p.text("░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\r");
p.set(align='center')
# color to red
p._raw(b'\x1b\x72\x00')
p._raw(b'\x1b\x72\x01')
p.text(":-)\n")
p.set(align='left')
# color to black
p._raw(b'\x1b\x72\x00')

# --- Beispiel für Überdrucken / Overprinting ---
# Die Frage war: mit welchem zeichen kann ich den drucker "cursor" zurücknehmen,
# oder eine neue zeile ohne feed machen, sodass ich dieselbe stelle zweimal bedrucke?
#
# Antwort: Das Zeichen dafür ist der "Carriage Return" (Wagenrücklauf),
# in Python als '\r' dargestellt. Er setzt den Cursor an den Anfang
# der aktuellen Zeile, ohne das Papier vorzuschieben (im Gegensatz zu '\n',
# was einen Zeilenvorschub bewirkt).

# Beispiel 2: Text "unterstreichen" durch Überdrucken
p.text("WICHTIG\r")
p.text("=======\n")

# Beispiel 3: Text "durchstreichen"
p.text("Durchgestrichen\r")
p.text("---------------\n")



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
# -- it looks like the printer is not able of FULL CUT!
p._raw(b'\x1D\x56\x42\x00')

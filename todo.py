from escpos.printer import Network

p = Network("192.168.1.191", profile="TM-U220") #Printer IP Address

p._raw(b'\x1b\x47\x01'); # activate Double-strike mode
p._raw(b'\x1b\x72\x00'); # set black
p.text("\n");

# \x1b\x33\x13 -> Setzt den Zeilenabstand auf 19 dots (hex 13 = dez 19)
p._raw(b'\x1b\x33\x13') # set line height 19 dots for binding
# p.tt("0123456789012345678901234567890ab\n");
p.text("╔═══════════════════════════════╗\n")
p.text("║                               ║\n")
p.text("║  Karton/Papier stellen        ║\n")
p.text("║                               ║\n")
p.text("╚═══════════════════════════════╝\n")
p._raw(b'\x1b\x32')      # reset line height

p.text("\n");
p.text("\n");

p._raw(b'0x1D,0x56,0x42,0x00') # paper cut

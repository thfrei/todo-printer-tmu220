from escpos.printer import Network

p = Network("192.168.1.191", profile="TM-U220") #Printer IP Address

p._raw(b'\x1b\x72\x00'); # set black
p._raw(b'\x1b\x74\x00'); # set black
p.text("\n");

p.qr("You ase")

p.text("\n");
p.text("\n");

p._raw(b'0x1D,0x56,0x42,0x00') # paper cut

from escpos.printer import Network

kitchen = Network("192.168.1.191", profile="TM-U220") #Printer IP Address
kitchen.text("Hello World\n")
kitchen.barcode('4006381333931', 'EAN13', 64, 2, '', '')
kitchen.cut()

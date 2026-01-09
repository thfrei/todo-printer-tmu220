from PIL import Image
from escpos.printer import Network

p = Network("192.168.1.191", profile="TM-U220") #Printer IP Address

p.set()
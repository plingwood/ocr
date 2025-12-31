import easyocr

reader = easyocr.Reader(['en'])
extract_info = reader.readtext('./images/till_receipt2.jpg')

for el in extract_info:
   print(el)
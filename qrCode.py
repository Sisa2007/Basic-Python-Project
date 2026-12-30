# qr code generation
import qrcode
data=input("Enter the website URL : ")
name=input("Enter the name of the QR code : ")

if not(name.endswith(".png")):
    name+=".png"
image=qrcode.make(data)
image.save(name)
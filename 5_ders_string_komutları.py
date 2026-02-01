metin = " Python Dersleri Çok Güzel "

print("ORJİNAL METİN", metin)
print("=" * 50)

print(metin.lower())
#lower() tüm harfleri küçük yapar

print(metin.upper())
#upper() tüm harfleri büyük yapar

print(metin.title())
#title() her kelimenin ilk harfini büyük yapar

print(metin.capitalize())
#capitalize() sadece cümlenin ilk harfini büyük yapar

print(metin.swapcase())
#swapcase() büyük harfleri küçük küçük harfleri büyük yapar

print("=" * 50)

print(metin.strip())
#strip() başımndaki ve sonundaki boşlukları siler

print(metin.lstrip())
#lstrip() sadece soldaki boşlukları siler

print(metin.rstrip())
#rstrip() sadexe sağdaki boşlukları siler

print("=" * 50)

print(metin.replace("Güzel","Harika"))
#replace() metin içindeki kelimeyi değiştirir

print(metin.split())
#split() metni boşluklara göre böler, liste yapar

print(metin.split(" "))
#split(" ") boşluk karakterine göre böler

print("=" * 50)

kelimeler = ["Python", "çok", "eğlenceli"]
print(" ".join(kelimeler))
#join() listeyi metne çevirir

print("=" * 50)

print(len(metin))
#len() metnin karakter sayısını verir

print(metin.count("o"))
#count() belirli harfin kaç kez geçtiğini sayar

print(metin.count("Python"))
#count() belirli kelimenin kaç kez geçtiğini sayar

print("=" * 50)

print(metin.find("Dersleri"))
#find() kelimenin başladıpı indexi verir (bulamazsa=-1)

print(metin.rfind("o"))
#rfind() sağdan başlayarak arar

print(metin.index("Python"))
#index() find gibi ama bulamazsa hata verir

print("=" * 50)

print(metin. isupper())
# isupper()  Tüm harfler büyük mü?

print(metin. islower())
# islower()  Tüm harfler küçük mü?

print(metin.istitle())
# İstitle()  Her kelimenin ilk harfi büyük mü?

print(metin.replace(" ", "").isalpha())
# isalpha()  Sadece harflerden mi olusuyor?

print(metin.isdigit())
# İsdigit()  Sadece rakamlardan mı olusuyor?

print(metin.replace("", "").isalnum())
#isalnum() harf ve rakamlardan mı oluşuyor?

print(metin.isspace())
# isspace()  Sadece bosluklardan mı olusuyor?  

print("=" * 50)

print(metin.strip().center(40, "-"))
#center() metn ortalar

print(metin.strip().ljust(40, "*"))
#ljust() metsni sola yaslar

print(metin.strip().rjust(40, "*"))
#rjust() metni sağa yaslar

print("=" * 50)

print(metin[0:6])
#[0:6] 0 ile 6 index arası alır

print(metin[-5:])
#son 5 karakteri alır

print(metin[::-1])
#metni tersten yazar

print("=" * 50)

encoded = metin.encode("utf-8")
print(encoded)
#metni byte formatına çevirir

print(encoded.decode("utf-8"))
#Byte'ı tekrar metne çevirir
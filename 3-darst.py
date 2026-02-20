sonlar=list(range(11))
sonlar_kivadirati=[]
for son in sonlar:
    sonlar_kivadirati.append(son**2)

print(sonlar)
print(sonlar_kivadirati)

dustlar=[]
print('5 ta eng yaqin dustingiz kim')
for n in range(5):
      
      dustlar.append(input(f"{n+1}-dustingizni ismini kiriting"))
      print(dustlar)
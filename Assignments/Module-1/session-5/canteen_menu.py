menu = ["Veg Sandwich", "Masala Dosa", "Pav Bhaji", "Pizza",
        "Burger", "Vadapav", "Manchurian", "Fried Rice"]
price=[100,90,120,100,50,50,80,70]

count=0
for i in menu:
   count+=1
   print(str(count)+"."+i)

total=0
costly_count=0
for i in price:
   total+=i
   

print(total)
   
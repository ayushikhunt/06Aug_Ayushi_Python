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
   if i>60:
      costly_count+=1
   

print(f"Total price of all dishes is:{total}.")
print(f"Number of dishes costing more than ₹60: {costly_count}")

a=10
for i in range(1,7):
   print(f"Day {i}:₹{a} off")
   a+=5

board = "Welcome To Our College Canteen"
vowels=0
spaces=0

for i in board:
   if i in "aeiouAEIOU":
      vowels+=1
   if i in " ":
      spaces+=1

print(f"Number of vowels is:{vowels}")
print(f"Number of spaces is:{spaces}")

#------------- OUTPUT --------------


"""
1.Veg Sandwich
2.Masala Dosa
3.Pav Bhaji
4.Pizza
5.Burger
6.Vadapav
7.Manchurian
8.Fried Rice
Total price of all dishes is:660.
Number of dishes costing more than ₹60: 6
Day 1:₹10 off
Day 2:₹15 off
Day 3:₹20 off
Day 4:₹25 off
Day 5:₹30 off
Day 6:₹35 off
Number of vowels is:12
Number of spaces is:4
"""


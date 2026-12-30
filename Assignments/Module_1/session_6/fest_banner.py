num=int(input("Enter number of rows(1-8):"))

for i in range(num):
   for j in range(i+1):
      print("*",end="")
   print()
print()
for i in range(num,0,-1):
   for j in range(i):
      print("*",end="")
   print()

# ------------ output ----------------

"""
Enter number of rows(1-8):4
*
**
***
****

****
***
**
*

"""
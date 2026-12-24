print("1.Area of Circle")
print("2.Area of Rectangle")
c=(int(input("Enter Your choice")))

if c==1:
   pie=3.14
   r=int(input("Enter radius:"))
   circle=pie*r*r
   print(f"Area of Circle is:{circle}")

else:

   h=int(input("Enter rectengle height:"))
   w=int(input("Enter rectangle width:"))
   rect=h*w
   print(f"Are of rectangle is {rect}")
   
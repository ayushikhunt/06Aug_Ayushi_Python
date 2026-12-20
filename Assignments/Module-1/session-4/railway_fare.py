km=float(input("Enter your Jourey Distance(In KM):"))
tclass=input("Enter Your Travel Class(SL,3A,2A):")
age=int(input("Enter Your Age:"))

if km>=0:
   print("Invalid Distance")
elif km<=3000:
   print("Invalid Distance")

if age>=1 or age<=120:
   print("Enter Valid Age!")

if tclass=='SL':
   fare=km*0.80
   print(f"Railway fare is {fare}")
   if age>=60:
      discount=fare*40/100
      final_disc=fare-discount
      print(f"Your Discount is {discount}")
      print(f"Your Final fare after discount is {final_disc}")
   elif age<=12:
      discount=fare*50/100
      final_disc=fare-discount
      print(f"Your Discount is {discount}")
      print(f"Your Final fare after discount is {final_disc}")

elif tclass=="3A":
   fare=km*2.10
   print(f"Railway fare is {fare}")

elif tclass=="2A":
   fare=km*3.00
   print(f"Railway fare is {fare}")

else:
   print("Enter Valid Travel Class!")
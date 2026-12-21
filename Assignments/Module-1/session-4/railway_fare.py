km=float(input("Enter your Jourey Distance(In KM):"))
tclass=input("Enter Your Travel Class(SL,3A,2A):")
age=int(input("Enter Your Age:"))

if km<=0:
   print("error: distance must be greater than 0")
elif km>3000:
   print("error: distance cannot be above 3000 km")
elif age < 1:
    print("error: age must be at least 1")
elif age > 120:
    print("error: age cannot be above 120")
else:
   if tclass=='SL':
      fare=km*0.80
      
      if age>=60:   
         discount=fare*40/100
      
      elif age<=12:
         discount=fare*50/100

      final_disc=fare-discount
      print("\n-----------Railway Ticket-----------")
      print(f"Travel Class is\t\t{tclass}")
      print(f"Journay Distance\t{km}")
      print(f"Age\t\t\t{age}")
      print(f"Base Fare\t\t{fare}")
      print(f"Discount\t\t{discount}")
      print("------------------------------------")
      print(f"Final Fare\t\t{final_disc}")

   elif tclass=="3A":
      fare=km*2.10
      print(f"Railway fare is {fare}")

   elif tclass=="2A":
      fare=km*3.00
      print(f"Railway fare is {fare}")

   else:
      print("Enter Valid Travel Class!")

# ----------------------- OUTPUT ----------------------------

"""
-----------Railway Ticket-----------
Travel Class is         SL
Journay Distance        250.0
Age                     65
Base Fare               200.0
Discount                80.0
------------------------------------
Final Fare              120.0
"""


"""
-----------Railway Ticket-----------
Travel Class is         SL
Journay Distance        100.0
Age                     8
Base Fare               80.0
Discount                40.0
------------------------------------
Final Fare              40.0
"""


"""
Enter your Jourey Distance(In KM):400
Enter Your Travel Class(SL,3A,2A):3A
Enter Your Age:35
Railway fare is 840.0
"""


"""Enter your Jourey Distance(In KM):-50  
Enter Your Travel Class(SL,3A,2A):2A
Enter Your Age:30
error: distance must be greater than 0
"""

"""
Enter your Jourey Distance(In KM):200
Enter Your Travel Class(SL,3A,2A):AC
Enter Your Age:40
Enter Valid Travel Class!
"""




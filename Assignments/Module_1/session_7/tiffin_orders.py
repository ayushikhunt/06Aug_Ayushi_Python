tiffin=0
bill=0
while True:
   if tiffin<=20 or tiffin>=10:
      pass
      # bluk discout to be added later.
      print()
      name=input("Enter customer name:")
      if name=="stop":
         break

      print("1.Regular ₹60")
      print("2.Jain ₹70")
      print("3.Special ₹90")
      choice=int(input("Enter Your choice:"))
      if choice==1:
         price=60
         print("Your choice is regular.")
      elif choice==2:
         price=70
         print("Your choice is jain.")
      elif choice==3:
         price=90
         print("Your choice is special.")
      else:
         print("Enter valid choice.")
         continue

      tiffin+=int(input("Enter num of tiffins:"))
      bill+=price*tiffin
   else:
      print("Kitchen full")
      break
print()
print("-----------------------------------")
print(f"Total no of tiffin is:{tiffin}")
print(f"Your final Bill amount:{bill}")



# --------------------- output -----------------------



"""
Enter customer name:Asha
1.Regular ₹60
2.Jain ₹70
3.Special ₹90
Enter Your choice:1
Your choice is regular.
Enter num of tiffins:3

Enter customer name:Ravi
1.Regular ₹60
2.Jain ₹70
3.Special ₹90
Enter Your choice:9
Enter valid choice.

Enter customer name:Mehul
1.Regular ₹60
2.Jain ₹70
3.Special ₹90
Enter Your choice:2
Your choice is jain.
Enter num of tiffins:12

Enter customer name:stop

-----------------------------------
Total no of tiffin is:15
Your final Bill amount:1230
"""
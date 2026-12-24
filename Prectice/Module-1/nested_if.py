a=int(input("Enter sub 1 marks:"))
b=int(input("Enter sub 2 marks:"))
c=int(input("Enter sub 3 marks:"))
d=int(input("Enter sub 4 marks:"))
if a>=40 and b>=40 and c>=40 and d>=40:
   total=a+b+c+d
   pr=total/400*100

   print("Total of is subject:",total)
   print("Percentage is ",pr)

   if pr>80:
      print("Grade: A+")
   elif pr>70:
      print("Grade: A")
   elif pr>60:
      print("Grade: B")
   elif pr>40:
      print("Grade: C")
else:
   print("Fail!")
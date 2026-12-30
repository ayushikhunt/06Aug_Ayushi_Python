cname=input("Enter customer name:")
iname=input("Enter Your Item name:")
qty=int(input("Enter the quantity:"))
price=float(input("Enter the price per unit:"))

tot_price=price*qty
gst=tot_price*5/100
final_price=tot_price+gst
final_amt=final_price

print("-----------------------------")
print('\"Ram Kirana Store"\n')
print(f"Cutomer name is {cname},item is {iname} and quantity is {qty}.")
print("\nQuantity is \t\t"+str(qty))
print("Total price is \t\t"+str(tot_price))
print("GST \t\t\t"+str(gst))
print("Final price is \t\t"+str(final_price))
print("------------------------------")
print("Final Amount is \t"+str(int(final_amt)))

# 1st Bill

"""
Enter customer name:Ayushi
Enter Your Item name:Mlik
Enter the quantity:4
Enter the price per unit:45.50
-----------------------------
"Ram Kirana Store"

Cutomer name is Ayushi,item is Mlik and quantity is 4.

Quantity is             4
Total price is          182.0
GST                     9.1
Final price is          191.1
------------------------------
Final Amount is         191
"""

# 2nd bill

"""
Enter customer name:Pooja
Enter Your Item name:weffers
Enter the quantity:2
Enter the price per unit:150
-----------------------------
"Ram Kirana Store"

Cutomer name is Pooja,item is weffers and quantity is 2.

Quantity is             2
Total price is          300.0
GST                     15.0
Final price is          315.0
------------------------------
Final Amount is         315"""
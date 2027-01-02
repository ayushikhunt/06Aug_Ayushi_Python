"""data=['Python','java','PHP','node','kotlin']
print(data)
print(data[0])
print(data[-1])
print(data[0:3]) #sliceing
print(data[2:])
print(data[:3])
print(len(data))"""

#-----------------------------------------------
"""
data[0]='android'
print(data)
"""
#---------------------------------

data=['Python','java','PHP','node','kotlin']

"""print(data)

for i in data:
   print(i)

if 'PHP' in data:
   print("Yes...")
else:
   print("No..")
"""
# ---------- method -----------------

print(data)

data.append('react') #last ma method add thai
data.insert(1,'c++') # koi specific place uper add karvu hoi to...
data.pop() # aapda list mathi last value delete karvi hoi to...
data.pop(2) #koi specific index uper ni value dele karvu hoi to...
data.remove('node') #koi specific value/data ne delete karva

# del data[0]    -# koi specific row del..
# del data       -#aakhu list del

# data.clear() ----- aakho data del thai only list dekhay
# data.reverse()
# data.short() --------# alphabetic order ma aave
# data.short(reverse=True) -----# z to a reverse ma krvu hoi ...

# print(data.count('java'))

# print(data)

newdata=data.copy()
print(newdata)

data(data+newdata) # 2 list ne merge karva...

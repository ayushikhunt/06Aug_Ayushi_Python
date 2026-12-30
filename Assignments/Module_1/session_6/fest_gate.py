# code=input("Enter the secret code:")
i=1
unlocked=True
while i<=3 and unlocked==True:
  code=input("Enter the secret code:")
  if code=="FEST26":
    print("Gate Unlocked.")
    unlocked=False
  else:
    print(("Locked after 3 worng attempts."))
  i+=1

name=input("Enter your name:")
count=0
while name!="done":
  name=input("Enter your name:")
  count+=1
print(f"Visiter count : {count}")
   
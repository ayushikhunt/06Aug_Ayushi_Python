fee=1500
rate=4.3
g_nm="fitbody"
open=True
workout=["Running", "Push-ups", "Cycling"]
details={'name':'xyz','age':20}

print("Fee:",type(fee))
print("Rating:",type(rate))
print("Gym_Name:",type(g_nm))
print("Workouts:",type(workout))
print("Trainer Details:",type(details))

fee_copy = fee

print("Before Changing:")
print(id(fee))
print(id(fee_copy))

fee_copy = 2000

print("After Changing:")
print(id(fee))
print(id(fee_copy))
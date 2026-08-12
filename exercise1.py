password = input("Enter password: ")

if (len(password) >= 8 and
  any(c.isdigit() for c in password) and
  any(c.isupper() for c in password) and
  any(c.islower() for c in password)):
  print("Password is valid.")
else: 
  print("Password does not meet criteria.")



password = input("What's your Password? ")
special = "!@_#$%&*?"

if len(password) < 8:
    print("Your Password is Weak.")
elif any(c.isupper() for c in password) and any(c in special for c in password):
    print("Your Password is Strong")
elif any(c.isupper() for c in password):
    print("Your Password is Average")
else:
    print("Your Password is Weak.")
# email slicer program

email = input("Enter your email: ")
#vina@gmail.com
index = email.index("@")

name=email[:index]
domain = email[index+1:]
print(f"You username is {name} and domain is {domain}")

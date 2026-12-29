# email slicer
email=input("Enter the email ID : ")
index=email.index("@")
username=email[:index]
domain=email[index+1:]
print(f"Your email username is an {username} and domain name {domain}")
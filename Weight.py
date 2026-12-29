weight=float(input("Enter your weight :"))
unit=input("Enter your unit they mention that K or U ?")
if unit=="K":
    weight = weight *2.205
    unit="lbs"
    print(f"Your weight in lbs{weight}{unit}")
elif unit == "U":
    weight = weight/2.205
    unit="kgs"
    print(f"Your weight in lbs{weight}{unit}")
else:
    print(f"{unit} has an not valid ,So give me the vaild K or U")
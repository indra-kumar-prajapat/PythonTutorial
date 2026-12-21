def add(firstname: str| None, lastname : str = None ):
    # if firstname is list[int]:
    #    for item in firstname:
    #       print(item.bit_count())
    if firstname is str :
        firstname.capitalize()
    return firstname + " " +lastname


fName = "Bill"
lName ="Gates"

name = add(fName , lName)

print("Full Name > ", name)


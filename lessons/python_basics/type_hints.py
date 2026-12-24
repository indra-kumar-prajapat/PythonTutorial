# Combine optional name parts after normalizing missing values.
def add(firstname: str | None, lastname: str | None = None) -> str:
    # if firstname is list[int]:
    #    for item in firstname:
    #       print(item.bit_count())
    if firstname is None:
        firstname = ""
    if lastname is None:
        lastname = ""
    if isinstance(firstname, str):
        firstname = firstname.capitalize()
    return firstname + " " + lastname


fName = "Bill"
lName ="Gates"

name = add(fName , lName)

print("Full Name > ", name)


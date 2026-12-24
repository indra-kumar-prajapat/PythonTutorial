
# Examples of dictionaries, bytes, and basic collection operations.
user = {
    "id": 101,
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "age": 25,
    "is_active": True
}


value = user.get('name2', 'indraaa')
print(f"Value >> {value}")

data = b"Hello"

print(type(data))

# =============================

# users = ("Sohan", "Rohit", "indra")
# usersList = ["Sohan", "Rohit", "indra"]
#
#
# usersList[1] = " Rahul "
#
# for user in users:
#     print(f"User Name > {users[1]}")



#-------------------------------------

# users = [
#     {"id" : 1, "name" : "Mohit"},
#     {"id" : 2, "name" : "Sohan"},
#     {"id" : 3, "name" : "Indra"},
# ]

# print("Users > ",users)

# for user in users:
#     # print(f"User > {user}")
#     print(f"User Name> {user["name"]}")
#     if user["name"] == "Sohan":
#         print('>>  Sohan name found!!')
#


# ======================----------------------------
# email = "   Johnyopmail.com  "

# try:
#     value = email.index('x')
#     print(value)
# except:
#     print("Except printss")
# else : print("Value > ", value)

# print("Email >> ",email.startswith(' ') )

# users = ["Rohit", "Sohan", 'Sanjay', "indra"]

# try:
#     value = users.index()
# except :
#     print("Error > ")
# else:
#

# value = users.extend(["Hello", "Man"])
# value = users.insert(0, "hello")
# value = len(users)
# print('value> ', value)
#
#
# print("Users >> ", users)

# Standalone Pydantic parsing example.
from datetime import datetime

from pydantic import BaseModel


class User(BaseModel):
    id: int | None= None
    name: str = "John Doe"
    signup_ts: datetime | None = None
    friends: list[int] = []


external_data = {
    "id": "123",
    "signup_ts": "2017-06-01 12:22",
    "friends": [1, "2", b"3"],
}
user = User(**external_data)
print(user)
# > User id=123 name='John Doe' signup_ts=datetime.datetime(2017, 6, 1, 12, 22) friends=[1, 2, 3]
print(user.id)
# > 123


# @app.get("/items/item_id")
# def read_item(item_id: int, q : str | None = None):
#     return {"item_id": item_id, "q" :  q, "msg" : "Api success"}
#
# @app.get("/is_num")
# def is_num(number: str):
#     if number.isdigit():
#         return {"msg": "Success, Input is a number!"}
#     else:
#         return{"msg": "Failed! Input is not a number"}
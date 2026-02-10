# Exercise 1: Refactor to Dataclasses
from dataclasses import dataclass

# TODO: Convert this dictionary structure into nested Dataclasses
# data = {
#     "id": 1,
#     "username": "jdoe",
#     "profile": {
#         "email": "jdoe@example.com",
#         "active": True
#     }
# }

@dataclass
class Profile:
    pass

@dataclass
class User:
    pass

# Create an instance of User and print it

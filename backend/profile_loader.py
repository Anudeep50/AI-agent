import json


def load_profile():

    with open("profile.json", "r") as file:
        return json.load(file)
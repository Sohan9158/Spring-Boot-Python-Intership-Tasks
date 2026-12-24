
import json
from datetime import datetime, date

# Read JSON file
with open("input.json", "r") as file:
    data = json.load(file)

# Get today's date
today = date.today()

# Check expiry of each authentication key
for key, value in data.items():

    if key.endswith("CreatedOn"):
        auth_key = key.replace("CreatedOn", "")

        created_date = datetime.strptime(
            value, "%d-%m-%Y"
        ).date()

        days = (today - created_date).days

        if days >= 25:
            print(auth_key, "is EXPIRED")
        elif days < 0:
            print(auth_key, "has an INVALID future date")
        else:
            print(auth_key, "is NOT EXPIRED")

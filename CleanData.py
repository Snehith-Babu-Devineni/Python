import json
filename = "drive/MyDrive/Colab Notebooks/Data.json"
def openFile(filename):
  with open(filename,"r") as f:
    data = json.load(f)
    return data

data = openFile(filename)

from enum import unique
def clean_data(data):
  text_to_num = {"one":1,"two":2,"three":3,"four":4,"five":5}
  cleaned_data = []
  unique_users = set()

  for user in data:
    raw_rating = user["rating"].strip().lower()
    if(raw_rating in text_to_num):
       raw_rating = text_to_num[raw_rating]


    raw_age = user.get("age")
    if(raw_age == None):
       user["age"] = None


    if(user["name"].strip() in unique_users):
       continue
    unique_users.add(user["name"].strip())
    cleaned_data.append(user)

  return cleaned_data

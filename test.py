import requests

base_url = "http://127.0.0.1:5000/"

# response = requests.post(base_url + "school/" + str(i+1), data[i])
# print(response.json())

response = requests.put(base_url + "school/4", {"website":"http://www.gadsdenstate.edu/", "public":"Y"})
print(response.json())

response = requests.get(base_url + "school/4")
print(response.json())
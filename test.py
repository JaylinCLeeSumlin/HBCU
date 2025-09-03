import requests

base_url = "http://127.0.0.1:5000/"

data = [{"name":"Alabama A&M University", "state":"AL", "city":"Normal", "website":"http://www.aamu.edu/", "type":"4 Year", "public":"N"},
        {"name":"Alabama State University", "state":"AL", "city":"Montgomery", "website":"http://www.alasu.edu/", "type":"4 Year", "public":"Y"},
        {"name":"Bishop State Community College", "state":"AL", "city":"Mobile", "website":"http://www.bishop.edu/", "type":"2 Year", "public":"Y"},
        {"name":"Gadsden State Community College", "state":"AL", "city":"Gadsen", "type":"2 Year"}]

for i in range(len(data)):
    response = requests.post(base_url + "school/" + str(i+1), data[i])
    print(response.json())

response = requests.put(base_url + "school/4", {"website":"http://www.gadsdenstate.edu/", "public":"Y"})
print(response.json())

response = requests.get(base_url + "school/4")
print(response.json())
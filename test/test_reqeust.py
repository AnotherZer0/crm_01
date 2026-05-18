import requests

local_url = "http://127.0.0.1:8000"

print(requests.post(local_url).text)
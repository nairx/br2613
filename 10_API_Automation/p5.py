import requests 

url = "http://127.0.0.1:8000/api/products/2"

response = requests.delete(url)

print(response.text)

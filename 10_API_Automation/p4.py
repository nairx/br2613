import requests 

url = "http://127.0.0.1:8000/api/products/1"

data = {
    "name":"Product 1",
    "price":999
}

response = requests.put(url,json=data)

print(response.text)

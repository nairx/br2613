import requests 

url = "http://127.0.0.1:8000/api/products"

product = {
    "name":"Product 1",
    "price":100
}

response = requests.post(url,json=product)

print(response.status_code)
print(response.json())
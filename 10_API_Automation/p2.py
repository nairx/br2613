import requests 

url = "http://127.0.0.1:8000/api/products"

product = {
    "name":"Product 3",
    "price":500
}

response = requests.post(url,json=product)

print(response.status_code)
print(response.json())
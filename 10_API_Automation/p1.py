import requests 

# url = "https://jsonplaceholder.typicode.com/users"
url = "http://127.0.0.1:8000/api/products"

response = requests.get(url)

print(response.text)
print(response.status_code)
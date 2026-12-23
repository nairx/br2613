import requests 

# url = "https://jsonplaceholder.typicode.com/users"
url = "http://127.0.0.1:8000/api/products"

token = "your_token_number"

headers = {
    "Authorization":f"Bearer {token}",
    "Accept":"application/json"
}

try:
    response = requests.get(url,headers=headers)
    print(response.text)
    print(response.status_code)
except requests.exceptions.Timeout:
    print("Timeout")
except:
    print("Something went wrong")
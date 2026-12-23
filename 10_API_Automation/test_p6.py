import requests

base_url = "http://127.0.0.1:8000/api"

def test_get_products():
    response = requests.get(f"{base_url}/products",timeout=10)
    assert response.status_code == 200

def test_get_invalid_product():
    response = requests.get(f"{base_url}/product/9999",timeout=10)
    assert response.status_code == 404
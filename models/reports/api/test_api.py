import requests

url = "http://127.0.0.1:8000/predict"

payload = {
    "document_text": "hospital bill patient medicine doctor consultation amount"
}

response = requests.post(
    url,
    json=payload
)

print(response.json())
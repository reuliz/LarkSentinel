import requests

url_local = "http://127.0.0.1:5000/netlify-webhook"

fake_payload = {
    "name": "Proyecto Hackathon Test",
    "branch": "main",
    "error_message": "Command failed with exit code 1. SyntaxError: Unexpected token '<'",
    "commit_url": "https://github.com/tu-usuario/tu-repo"
}

print("Enviando webhook simulado...")
response = requests.post(url_local, json=fake_payload)
print(f"Respuesta del servidor: {response.text}")
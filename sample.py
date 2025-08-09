from google import genai

# API Key directamente en el código
API_KEY = "YOUR_API_KEY"

# Creamos el cliente con la API Key
client = genai.Client(api_key=API_KEY)

# Solicitud al modelo
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="¿Qué es el Google IO Extended?"
)

print(response.text)
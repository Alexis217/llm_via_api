from google import genai  # importamos la librería genai
from google.genai import types  # para usar Part.from_bytes
from dotenv import load_dotenv  # importamos dotenv
import os

# Cargamos las variables de entorno desde el archivo .env
load_dotenv()

# Obtenemos la API key desde el entorno
API_KEY = os.getenv("API_KEY")

# Creamos un cliente de genai con la API_KEY
client = genai.Client(api_key=API_KEY)

# Ruta y tipo MIME de la imagen
YOUR_IMAGE_PATH = './alonso.jpg'
YOUR_IMAGE_MIME_TYPE = 'image/jpeg'  # estándar MIME

# Leemos la imagen en bytes
with open(YOUR_IMAGE_PATH, 'rb') as f:
    image_bytes = f.read()

# Generamos contenido con el modelo Gemini analizando la imagen
response = client.models.generate_content_stream(
    model='gemini-2.0-flash-001',
    contents=[
        '¿Qué color es el coche?',
        types.Part.from_bytes(data=image_bytes, mime_type=YOUR_IMAGE_MIME_TYPE),
    ],
)

# Iteramos sobre la respuesta en streaming
for chunk in response:
    print(chunk.text, end='', flush=True)

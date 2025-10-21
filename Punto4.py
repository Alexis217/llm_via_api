from google import genai #importamos la libreria genai
from dotenv import load_dotenv #importamos la libreria dotenv
import os

load_dotenv() #cargamos las variables de entorno desde el archivo .env
API_KEY= os.getenv("API_KEY") #obtenemos la variable de entorno API_KEY
#creamos un cliente de genai con la API_KEY
client = genai.Client(api_key=API_KEY)
#generamos contenido con el modelo gemini-2.5-flash
response = client.models.generate_content_stream(
model= "gemini-2.5-flash",
contents="Cuando es el dia del programador?",
)
for chunk in response: #iteramos sobre la respuesta
    print(chunk.text, end="", flush=True) #imprimimos cada fragmento de la respuesta
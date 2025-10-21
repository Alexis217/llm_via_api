# 🚀 Uso de la API de Gemini con Python

## 🧠 1. Elección de la API

Para una **startup con recursos limitados**, la **API de Gemini** es la opción más adecuada debido a su **simplicidad, bajo costo y facilidad de implementación**.  
Permite concentrarse en la **innovación** y la **experiencia del usuario**, en lugar de la infraestructura.

En cambio, **Vertex AI** sería más apropiado para una **gran empresa** con necesidades avanzadas de **seguridad**, **privacidad** y **escalabilidad**, como bancos o instituciones gubernamentales.

## ⚙️ 2. Documentacion de los pasos que hice hasta el 4º punto

1. Inicializar el proyecto con:

   ```bash
   uv init
   ```

2. Crear y activar el entorno virtual:

   ```bash
   uv venv
   .venv\Scripts\activate
   ```

3. Instalar las dependencias necesarias:

   ```bash
   uv pip install google-genai python-dotenv
   ```

4. Crear un archivo `.env` con la clave API:

   ```env
   API_KEY=TU_CLAVE_DE_API
   ```

5. Para probar el proyecto debe clonar el repositorio:

   ```bash
   git clone https://github.com/alonso-p/Python_para_ciencia_de_datos.git
   ```

   luego crear el el entorno virtual:

   ```bash
   uv venv
   .venv\Scripts\activate
   ```

   y por ultimo ejecutar el comando:

   ```bash
   uv sync
   ```

---

## 💬 3. Ejemplo básico de uso

1. uv run punto3.py

```python
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="¿Cuándo es el día del programador?"
)
print(response.text)
```

📆 **Salida:**

> El Día del Programador se celebra el **día 256 del año**.
> Esto es porque 256 es 2 elevado a la 8 (2^8), que es el número de valores que se pueden representar con un byte de 8 bits, un concepto fundamental en la informática.
>
> - En la mayoría de los años, esto cae el **13 de septiembre**.
> - En los años bisiestos (como 2020, 2024), cae el **12 de septiembre**.

la latencia que vi fue de mas o menos 5 segundos.

---

## 🔁 4. Ejemplo con streaming de respuesta

2. uv run punto4.py

```python
response = client.models.generate_content_stream(
    model="gemini-2.5-flash",
    contents="¿Cuándo es el día del programador?"
)

for chunk in response:  # iteramos sobre la respuesta
    print(chunk.text, end="", flush=True)  # imprimimos cada fragmento de la respuesta
```

🧩 **Salida (fragmentada):**

> El Día del Programador se celebra generalmente el **día 256 del año**.
> Esto significa que:
>
> - En un año **no bisiesto**, cae el **13 de septiembre**.
> - En un año **bisiesto**, cae el **12 de septiembre**.
>
> La razón de elegir el día 256 es porque 256 (2 elevado a la octava potencia, 2^8) es el número de valores distintos que se pueden representar con un byte de 8 bits, un número muy relevante en la informática.

la latencia que vi fue de mas o menos 3 segundos.

---

## 🖼️ 5. Ejemplo con imagen

3. uv run punto5.py

```python
response = client.models.generate_content_stream(
    model='gemini-2.0-flash-001',
    contents=[
        '¿Qué color es el coche?',
        types.Part.from_bytes(data=image_bytes, mime_type=YOUR_IMAGE_MIME_TYPE),
    ],
)
```

la descricion genera de la imagen fue el color del F1.

🎨 **Salida:**

> El coche es de color verde.

---

## 🧩 Requisitos

- Python 3.x
- [uv](https://github.com/astral-sh/uv)
- [google-genai](https://pypi.org/project/google-genai/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

---

import os
import requests
from dotenv import load_dotenv

# Carga las variables del archivo .env al entorno del programa
load_dotenv()

access_token = os.getenv("ML_ACCESS_TOKEN")

# Validación rápida antes de consultar la API
if not access_token:
    raise ValueError("Falta ML_ACCESS_TOKEN en el archivo .env")

url = "https://api.mercadolibre.com/sites/MLA/search"
params = {
    "q": "auriculares",
    "limit": 5
}
headers = {
    "Authorization": f"Bearer {access_token}"
}

respuesta = requests.get(url, params=params, headers=headers)

if respuesta.status_code == 200:
    datos = respuesta.json()
    productos = datos.get("results", [])

    for producto in productos:
        titulo = producto.get("title")
        precio = producto.get("price")
        precio_original = producto.get("original_price")

        print(f"Producto: {titulo}")
        print(f"Precio actual: ${precio} | Precio anterior: {precio_original}")
        print("-" * 40)
else:
    print(f"Error en la consulta: {respuesta.status_code}")
    print("Detalle:", respuesta.text)
import requests

base_url = "https://cl.dolarapi.com"

endpoint_dolar = "/v1/cotizaciones/usd"

respuesta =requests.get(f"{base_url}{endpoint_dolar}")

try:
    data = respuesta.json()
    print(data)
except:
    print(respuesta)
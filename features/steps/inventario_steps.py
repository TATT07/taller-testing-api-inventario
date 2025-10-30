from behave import given, when, then
import requests

API_URL = "http://localhost:5000/api/productos"

@given('un producto con nombre "{nombre}"')
def step_dado_producto(context, nombre):
    context.payload = {"nombre": nombre, "precio": 10.5, "stock": 5}

@when("lo envío a la API")
def step_envio_api(context):
    context.resp = requests.post(API_URL, json=context.payload)

@then("la respuesta debe tener código 201")
def step_verificar_codigo(context):
    assert context.resp.status_code == 201, f"status fue {context.resp.status_code}"

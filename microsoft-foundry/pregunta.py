# Pregunta a un agente de Microsoft Foundry desde tu código, sin contraseñas.
# 1. Cambia PROYECTO por la dirección de tu proyecto y "ayudante-siniestros" por el nombre de tu agente.
# 2. Instala la identidad de Azure: pip install azure-identity
# 3. Entra con tu cuenta: az login
# 4. Ejecuta: python3 pregunta.py "¿Cómo va el parte 1042?"
import json, sys, urllib.error, urllib.request
from azure.identity import AzureCliCredential
PROYECTO = "https://TU-RECURSO.services.ai.azure.com/api/projects/TU-PROYECTO"
PUERTA = PROYECTO + "/agents/ayudante-siniestros/endpoint/protocols/openai/responses?api-version=v1"
llave = AzureCliCredential().get_token("https://ai.azure.com/.default").token
peticion = urllib.request.Request(PUERTA, json.dumps({"input": sys.argv[1]}).encode(),
    {"Authorization": "Bearer " + llave, "Content-Type": "application/json"})
try:
    respuesta = json.load(urllib.request.urlopen(peticion))
except urllib.error.HTTPError as error:  # por ejemplo, 429 si se ha pasado el tope de gasto
    sys.exit(f"{error.code} {error.read().decode()}")
for paso in respuesta["output"]:
    for trozo in paso.get("content") or []:
        print(trozo.get("text", ""))
print(respuesta["usage"]["total_tokens"], "tokens")

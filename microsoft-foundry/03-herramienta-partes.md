# Conectar el agente con un programa (OpenAPI)

Para «Herramientas» → «Personalizado» → «Herramienta OpenAPI», en un agente de Microsoft Foundry.

## 1. El programa de ejemplo

La carpeta [documentos/api-partes](documentos/api-partes) hace de programa de siniestros: son archivos JSON que se leen por su número. Sube el contenido de `partes` a cualquier sitio que sirva archivos por HTTPS, dentro de una carpeta `partes`, y comprueba en el navegador que `https://TU-DIRECCION/partes/1042.json` responde.

Quien tenga la dirección puede leerlos: usa solo datos de ejemplo.

## 2. La carta de la herramienta

En [documentos/api-partes/openapi.json](documentos/api-partes/openapi.json), cambia `TU-DIRECCION` por la tuya y pega el contenido en el esquema. Nombre de la herramienta: `partes`.

## 3. Lo que hay que añadir a las instrucciones

Sin esta frase, el agente puede tener la herramienta y no usarla:

```
Para el estado de un parte, consulta la herramienta partes con su número; si no existe, dilo.
```

Para que un número que no existe no acabe en un error:

```
Mira antes la lista de partes abiertos: si el número no está, responde que no consta y no lo consultes.
```

Límite: un parte cerrado tampoco está en la lista de abiertos. Si puedes tocar el programa, es mejor que responda «no encontrado» sin dar un error.

## 4. Preguntas de prueba

- ¿Cómo va el parte 1042?
- ¿Cómo va el parte 9999? (no existe)

Mira debajo de la respuesta si aparece `openapi_call`: así sabes que ha consultado el programa.

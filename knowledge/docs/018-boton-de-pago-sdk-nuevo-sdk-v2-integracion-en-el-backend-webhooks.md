# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Webhooks

- URL: https://merchants.modo.com.ar/docs/23d9d449-a132-4cbb-8466-d8086d90b41c
- Título: Webhooks
- Actualizado: 2026-01-07T00:42:01.271Z

## Detalle

El webhook es un endpoint de ‘escucha’ en el backend de la tienda para recibir notificaciones o cambios de estado desde MODO. Esta URL es solicitada al momento de registrar la tienda en los servicios de MODO.

Para garantizar un rendimiento óptimo del webhook, es imperativo seguir las siguientes pautas:

- 

**Respuesta Inmediata:**

  - 

El servidor debe devolver siempre un código de estado HTTP 200 inmediatamente después de recibir la solicitud del webhook.
  - 

Esta respuesta debe ser instantánea y no debe depender del procesamiento interno.

- 

**Procesamiento Asincrónico:**

  - 

El procesamiento interno de la notificación debe realizarse de manera asincrónica.
  - 

Se recomienda no bloquear el hilo de ejecución principal del servidor para permitir una gestión eficiente de múltiples solicitudes simultáneas

## **Signature**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/webhook#signature)

El campo signature es un objeto que se encuentra siempre como atributo del objeto enviado por el webhook, que comprende una Json Web Signature en formato Flat (RFC-7515#Sección 7.2.2). Recomendamos usar una librería para verificar la firma contra el conjunto de JSON Web Keys que se encuentra en el siguiente link, que también les va a permitir extraer el payload firmado del objeto JWS.

⚠️ **Importante**: requerimos que el procedimiento de descargar el conjunto de JWKs del endpoint se realice una única vez, y puede ser al momento de inicializar su aplicación; y NO realizarlo en cada llamada al webhook, esto mejorará la performance.

**Endpoint**

- 

Preproducción: [https://merchants.preprod.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json](https://merchants.preprod.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json)
- 

Producción: [https://merchants.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json](https://merchants.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json)

*Una vez realizado el decode de la JWS con la librería elegida, y con el payload de la JWS, nos queda comparar el mismo contra el cuerpo del callback. El payload firmado es un string con formato JSON (resultado de JSON.stringify en javascript), éste string se puede parsear y comparar contra los campos que son de interés y son recibidos en el cuerpo del callback, esta comparación de campos debería dar como resultado la misma información. A continuación compartimos un fragmento de código hecho en javascript y que puede servir como inspiración:*

```
import { JWS, JWK } from 'node-jose';

let modoKeyStore;

async function initModoKeyStore() {
  const jwksUrl = 'https://merchants.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json';
  const response = await fetch(jwksUrl);
  const parsedResponse = await response.json();
  modoKeyStore = await JWK.asKeyStore(parsedResponse);
}

async function verifySignature(body) {
  const verificationResult = await JWS.createVerify(modoKeystore).verify(
    body.signature
  );

  delete body.signature;
  return isEqual(
    body,
    JSON.parse(verificationResult.payload.toString())
  );
}
```

## **Estados**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/webhook#estados)

Existen diferentes estados por el cuál transita la Payment Request, y estos serán notificados vía este medio, a continuación se podrá verificar cada uno de los estados y sus diferencias.

****

****

[](https://merchants.modo.com.ar/docs/bc18ce42-0a1e-463a-8550-9f32983ffa2c)

[](https://merchants.modo.com.ar/docs/9e8fab98-7760-4790-bd51-208f2e4e45ac)

[](https://merchants.modo.com.ar/docs/1dd1e5fc-b923-481e-b1d9-7d82f8ba4b00)

[](https://merchants.modo.com.ar/docs/5a9a2cd3-fc97-41f1-aee6-28897e688b09)

| Status | Detalle |
| --- | --- |
| CREATED | Payment Request creada |
| SCANNED | QR escaneado |
| PROCESSING | Pago en proceso |
| ACCEPTED | Pago efectuado exitosamente |
| REJECTED | Pago rechazado |

Nosotros reintentamos la notificación de los estados APPROVED  y REJECTED  con un máximo de 3 veces, únicamente para errores 500 o superiores.

- 

`T0` = 1er notif
- 

`T1` = `T0` + 2s
- 

`T2` = `T1` + 4s
- 

`T3` = `T2` + 8s

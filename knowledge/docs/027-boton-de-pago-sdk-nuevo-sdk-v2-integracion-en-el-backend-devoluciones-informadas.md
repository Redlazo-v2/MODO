# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Devoluciones informadas

- URL: https://merchants.modo.com.ar/docs/1e2884fb-279a-4dc6-8b52-e151bde2800e
- Título: Devoluciones informadas
- Actualizado: 2026-10-27T18:35:40.945Z

Esta API permite informar, en un solo lote, las devoluciones de pagos con tarjeta que el comercio realizó directamente en el gateway de pagos. Cada devolución informada se verifica contra el gateway y, cuando se confirma, se registra en el pago. A continuación, se detallan los procedimientos y parámetros necesarios para informar devoluciones. 

**Importante:** una respuesta `202 Accepted` confirma que el lote fue recibido y validado. **No confirma la devolución.** La devolución queda registrada solo después de que MODO la verifica con el gateway, y su resultado se consulta en la información del pago.

Este endpoint no ejecuta devoluciones: solo informa devoluciones ya realizadas en el gateway. Para devolver un pago desde MODO se sigue utilizando el endpoint de [devoluciones de pagos simples](https://merchants.modo.com.ar/docs/06de9e0c-7507-4661-b4ee-b493a25184c4).

**Gateways soportados**

- 

Decidir
- 

Decidir Plus
- 

IPG
- 

GETNET

Los pagos procesados por otros gateways o con otros medios de pago (por ejemplo, Line o pagos con cuenta bancaria) se rechazan con el motivo `unsupported_payment`.

## Autenticación

Para acceder a esta API, se requiere autenticación mediante un token de acceso. Es el mismo token que se utiliza para crear payment requests.

**Nota:** cada pago informado debe pertenecer al comercio dueño del token. Un pago de otro comercio se informa como no encontrado, igual que un pago inexistente.

## Informar devoluciones

**Endpoint**

POST {{base_url}}/v2/payment-requests/refunds/reported

**Headers**

``

``

``

``

``

| Header | Valor | Requerido |
| --- | --- | --- |
| Authorization | Bearer <token-de-acceso> | ✅ |
| Content-Type | application/json | ✅ |
| User-Agent | Nombre del comercio | ✅ |

**Parámetros de la solicitud**

El cuerpo de la solicitud es un lote con una lista de devoluciones informadas, una por pago.

| Parámetro | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| items | array | ✅ | Devoluciones informadas. Mínimo 1 y máximo 500 ítems por lote. |
| items[].payment_request_id | string (UUID) | ✅ | ID de la payment request cuyo pago fue devuelto en el gateway. Es el único identificador del ítem. |
| items[].amount | float | ❌ | Monto devuelto. Debe ser positivo, tener un máximo de 2 decimales y no superar el monto del pago. Si no se recibe, se asume el monto total del pago. |
| items[].acquirer_reference | string | ❌ | Referencia de la devolución en el gateway, de uso libre. Un máximo de 255 caracteres. |

 

**Importante:**

- 

El lote se procesa completo o no se procesa. Si un ítem es inválido, se rechaza todo el lote y no se registra ninguna devolución. Es necesario corregir o quitar los ítems rechazados y reenviar el lote completo.
- 

Cada pago puede informarse una sola vez por lote.
- 

La devolución debe informarse después de realizarla en el gateway, no antes.

**Ejemplo de cuerpo de solicitud**

```
{
  "items": [
    {
      "payment_request_id": "4c1f9f6e-1a90-4a9a-9f0a-0b4a0b9d4b1b",
      "amount": 1500.00,
      "acquirer_reference": "ticket 4471 lote 12"
    },
    {
      "payment_request_id": "9a7e2c3d-5b6f-4e1a-8c2d-3f4e5a6b7c8d"
    }
  ]
}
```

**Ejemplo de solicitud con cURL**

```
curl -X POST \
  https://merchants.preprod.playdigital.com.ar/v2/payment-requests/refunds/reported \
  -H 'Content-Type: application/json' \
  -H 'User-Agent: <Merchant-Name>' \
  -H 'Authorization: Bearer <token-de-acceso>' \
  -d '{
    "items": [
      { "payment_request_id": "4c1f9f6e-1a90-4a9a-9f0a-0b4a0b9d4b1b", "amount": 1500.00 },
      { "payment_request_id": "9a7e2c3d-5b6f-4e1a-8c2d-3f4e5a6b7c8d" }
    ]
}'
```

El valor `<Merchant-Name>` mostrado en los ejemplos es solo un placeholder. Debe reemplazarse por el **nombre real** del comercio. En caso de no enviar este header, la solicitud será rechazada.

## Respuesta exitosa: lote recibido

Código de estado: **202** Accepted

Todos los ítems son válidos y quedaron en verificación con el gateway.

```
{
  "batch_id": "b7d2e1f0-3c4a-4b5d-9e6f-7a8b9c0d1e2f",
  "accepted": 2,
  "results": [
    { "payment_request_id": "4c1f9f6e-1a90-4a9a-9f0a-0b4a0b9d4b1b", "status": "accepted" },
    { "payment_request_id": "9a7e2c3d-5b6f-4e1a-8c2d-3f4e5a6b7c8d", "status": "accepted" }
  ]
}
```

**Detalle**

- 

**batch_id:** ID del lote. Se recomienda guardarlo para cualquier consulta posterior.
- 

**accepted:** cantidad de ítems recibidos para verificar.
- 

**results[].payment_request_id:** ID de la payment request informada.
- 

**results[].status:** siempre `accepted`.
 

**Importante:** `accepted` significa recibido, no devuelto. En este punto los pagos todavía no cambian de estado.

## Respuesta de error: lote rechazado

Código de estado: **400** Bad Request

Al menos un ítem es inválido y no se procesó ningún ítem del lote. La respuesta indica el resultado de cada ítem.

```
{
  "status_code": 400,
  "code": "INVALID_BATCH_ITEMS",
  "message": "The batch was not processed: fix the rejected items and resend the whole batch",
  "valid": 1,
  "rejected": 1,
  "results": [
    { "payment_request_id": "4c1f9f6e-1a90-4a9a-9f0a-0b4a0b9d4b1b", "status": "valid" },
    {
      "payment_request_id": "9a7e2c3d-5b6f-4e1a-8c2d-3f4e5a6b7c8d",
      "status": "rejected",
      "reason": "invalid_status",
      "current_status": "REJECTED"
    }
  ]
}
```

**Detalle**

- 

**status_code:** código de estado HTTP de la respuesta.
- 

**code:** siempre `INVALID_BATCH_ITEMS`.
- 

**message:** descripción del error.
- 

**valid:** cantidad de ítems válidos.
- 

**rejected:** cantidad de ítems rechazados.
- 

**results[].payment_request_id:** ID tal como se envió. No se informa si el ítem no lo incluía.
- 

**results[].status:** `valid` o `rejected`.
- 

**results[].reason:** motivo del rechazo (ver tabla siguiente). Solo en los ítems rechazados.
- 

**results[].message:** detalle del motivo.
- 

**results[].current_status:** estado actual del pago. Solo cuando `reason` es `invalid_status`.

**Motivos de rechazo**

``

````

``

``

``

``

``

``

``

| reason | Cuándo ocurre | Qué hacer |
| --- | --- | --- |
| invalid_item | Falta el payment_request_id, no es un UUID, o el amount es inválido (negativo, cero, con más de 2 decimales o mayor al monto del pago). | Corregir el ítem. |
| not_found | El pago no existe o pertenece a otro comercio. | Verificar el ID. |
| duplicate_in_batch | El mismo pago aparece más de una vez en el lote. | Dejar un solo ítem por pago. |
| invalid_status | El pago no está en un estado que admita devolución (por ejemplo, rechazado o ya devuelto en su totalidad). | Revisar current_status. No reenviar. |
| unsupported_payment | El gateway o el medio de pago del pago no admite devoluciones informadas. | No reenviar. |
| refund_in_progress | El pago tiene una devolución en curso. | Reintentar más tarde. |
| refund_attempts_exceeded | El pago alcanzó el máximo de intentos de devolución. | No reenviar y contactar a MODO. |

Un lote con más de 500 ítems también responde **400**, sin detalle por ítem.

## Otras respuestas de error

- 

**401 Unauthorized:** si el token es inexistente, inválido o está vencido. Renovar el token y reenviar.
- 

**500 Internal Server Error:** si el lote no pudo recibirse completo. Reenviar el lote completo.
- 

**503 Service Unavailable:** si el servicio no está disponible en ese momento. Reintentar más tarde con el lote completo.

**Nota:** reenviar un lote es seguro. Si una devolución ya fue verificada y registrada, el reenvío no la registra dos veces.

## Cómo conocer el resultado

El resultado de la verificación se consulta en la información del pago, mediante el endpoint de [obtención de información de pago](https://merchants.modo.com.ar/docs/a5f7149d-c550-4050-8fcf-6d4b28d2af4c):

GET {{base_url}}/v2/payment-requests/{{payment_request_id}}/data

El resultado no se notifica por webhook.

**Proceso de verificación**

1. 

El comercio realiza la devolución en el gateway.
1. 

El comercio informa la devolución con este endpoint y recibe un **202**.
1. 

MODO consulta la devolución en el gateway apenas recibe el lote, normalmente en segundos.
1. 

Si el gateway todavía no la refleja, MODO vuelve a consultar una sola vez, aproximadamente 10 minutos después.
1. 

Si el gateway confirma la devolución, MODO la registra y el pago cambia de estado. Si ninguna de las dos consultas la confirma, el pago queda como estaba.

Si a los 20 minutos de informada la devolución el estado del pago no cambió, el gateway no la confirmó. En ese caso, se puede volver a informar más tarde.

**Estados del pago**

``

``

``

``

| Estado (status) | Significado |
| --- | --- |
| PARTIAL_REFUND | Devolución parcial verificada y registrada. |
| REFUNDED | Pago devuelto en su totalidad, verificado y registrado. |
| ACCEPTED (sin cambios) | La devolución todavía no fue confirmada por el gateway. |

Cada devolución registrada se agrega al historial de `transactions`, con su monto y su estado. Los estados posibles de una devolución en `transactions` son:

``

``

````

``

| Estado | Significado |
| --- | --- |
| REFUND_PENDING | Devolución en curso. Mientras está en este estado, no se informan los datos de conciliación ni paid_at. |
| PARTIAL_REFUND / REFUNDED | Devolución cerrada con éxito. |
| REFUND_REJECTED | Devolución cerrada como rechazada. |

 

**Importante:** MODO registra el monto que confirma el gateway, no el monto informado en el lote. Si el gateway refleja un monto distinto al informado, el registro sigue al gateway.

## Recomendaciones

- 

Informar la devolución después de realizarla en el gateway, no antes.
- 

Enviar `amount` en las devoluciones parciales. Si no se envía, se asume el monto total del pago.
- 

Guardar el `batch_id` de cada lote aceptado.
- 

Consultar la información del pago para confirmar la devolución. No tomar el **202** como confirmación.

## Preguntas frecuentes

**¿Qué pasa si se informa dos veces la misma devolución?**
No se registra dos veces. MODO compara lo que el gateway tiene devuelto con lo que ya está registrado.

**¿Se pueden informar devoluciones de pagos de distintos días en el mismo lote?**
Sí. Cada ítem se verifica por separado; la única restricción es un ítem por pago.

**¿Qué pasa si una devolución no se confirma?**
El pago no cambia de estado. Se puede volver a informar más tarde, cuando el gateway la refleje.

**¿Este endpoint sirve para devolver un pago?**
No. Solo informa devoluciones ya realizadas en el gateway. Para devolver un pago desde MODO se utiliza el endpoint de [devoluciones de pagos simples](https://merchants.modo.com.ar/docs/06de9e0c-7507-4661-b4ee-b493a25184c4).

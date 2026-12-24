# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Devoluciones Split de Pagos

- URL: https://merchants.modo.com.ar/docs/036f464a-7459-439b-825c-9aa9eb2053ff
- Título: Devoluciones Split de Pagos
- Actualizado: 2026-04-27T21:57:24.707Z

Los reembolsos proporcionan la posibilidad de devolver fondos a los clientes por transacciones previas. Esta funcionalidad está disponible en nuestra API de pagos para ecommerce. A continuación, se detallan los procedimientos y parámetros necesarios para realizar reembolsos.

ℹ️ **Importante:**

Todas las devoluciones/anulaciones deben realizarse por este flujo. Si la cancelación se gestiona por fuera de este circuito, MODO no recibe la actualización de estado y, en transacciones asociadas a promociones, el cashback no podrá anularse correctamente, dado que la operación continuará figurando como aprobada en MODO.

**Devoluciones Split de Pagos Gateways Line y Decidir**

**Autenticación**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#autenticaci%C3%B3n)

Para acceder a esta API, se requiere autenticación mediante un token de acceso.

**Crear Reembolso total del pago**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#crear-reembolso)

**Endpoint**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#endpoint)

POST {{base_url}}/v2/payment-requests/{{payment_request_id}}/refund

**Ejemplo de solicitud de Devolución total del pago** **con cURL**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#ejemplo-de-solicitud-con-curl)

A continuación se muestra un ejemplo de cómo realizar una solicitud de Reembolso total a la API utilizando cURL:

```
curl -X POST \
  https://merchants.preprod.playdigital.com.ar/v2/payment-requests/{{payment_request_id}}/refund \
  -H 'Content-Type: application/json' \
  -H 'User-Agent: <Merchant-Name>' \
  -H 'Authorization: Bearer <token-de-acceso>' \
```

El valor `<Merchant-Name>` mostrado en los ejemplos es solo un placeholder. Debe reemplazarse por el **nombre real **del comercio. En caso de no enviar este header, la solicitud será rechazada como ya lo explicamos [acá](https://merchants.modo.com.ar/docs/85ff91ff-c7f0-4cca-912b-aea058f0eb98).

**Respuesta Exitosa gateway Line.**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

```
{
    "amount": "91.000",
    "status": "REFUNDED",
    "reference_transaction_token": "0b03dd43-7793-4499-b271-f60ee3380609",
    "currency": "ARS",
    "message": "AUTORIZADA"
}
```

- 

**reference_transaction_token:** es el **external_intention_id** que se envía al crear la payment-request.
En el reporte de transacciones de Line es el **Id de operación**.

**Respuestas de Error:**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#respuestas-de-error)

- 

**400** **Bad Request**: Si faltan parámetros obligatorios o los parámetros son inválidos.
- 

**401** **Unauthorized**: Si las credenciales proporcionadas son incorrectas.
- 

**500** **Internal Server Error**: Si hay un error interno en el servidor.

**Crear Reembolso total/parcial de un subpago**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#crear-reembolso)

**Endpoint**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#endpoint)

POST {{base_url}}/v2/payment-requests/{{payment_request_id}}/refund/{{sub_payment_id}}

**Parámetros de la solicitud**

****

****

****

****

| Parámetro | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| amount | float | ❌ | La cantidad de dinero a reembolsar.Si no se recibe, se realizará por el total del subpago.Un máximo de 13 caracteres, y de 2 decimales en caso de corresponder. |

ℹ️ **Importante:**

Al realizar un reembolso, ten en cuenta las siguientes consideraciones:

- 

El monto del reembolso de un subpago no puede ser mayor que el valor total del subpago original especificado en la payment request.
- 

La suma de todos los reembolsos parciales asociados a un subpago, no puede exceder el monto total original del subpago.
- 

El monto del reembolso debe estar redondeado a un máximo de dos decimales.

Si no se cumplen estas condiciones, se producirá un error al intentar procesar el reembolso.

**Ejemplo de cuerpo de solicitud de Devolución parcial de un subpago**

```
{
    "amount": 100.00
}
```

**Para devolución total  de un subpago, no enviar el campo “amount”**

**Ejemplo de solicitud de Devolución parcial de un subpago con cURL**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#ejemplo-de-solicitud-con-curl)

A continuación se muestra un ejemplo de cómo realizar una solicitud de Reembolso parcial de un subpago a la API utilizando cURL:

```
curl -X POST \
  https://merchants.preprod.playdigital.com.ar/v2/payment-requests/{{payment_request_id}}/refund/{{sub_payment_id}} \
  -H 'Content-Type: application/json' \
  -H 'User-Agent: <Merchant-Name>' \
  -H 'Authorization: Bearer <token-de-acceso>' \
  -d '{
    "amount": 250.15
}'
```

El valor `<Merchant-Name>` mostrado en los ejemplos es solo un placeholder. Debe reemplazarse por el **nombre real **del comercio. En caso de no enviar este header, la solicitud será rechazada como ya lo explicamos [acá](https://merchants.modo.com.ar/docs/85ff91ff-c7f0-4cca-912b-aea058f0eb98).

**Ejemplo de solicitud de Devolución total de un subpago** **con cURL**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#ejemplo-de-solicitud-con-curl)

```
curl -X POST \
  https://merchants.preprod.playdigital.com.ar/v2/payment-requests/{{payment_request_id}}/refund/{{sub_payment_id}} \
  -H 'Content-Type: application/json' \
  -H 'User-Agent: <Merchant-Name>' \
  -H 'Authorization: Bearer <token-de-acceso>' \
```

**Respuesta Exitosa gateway Line.**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

```
{
    "amount": 42,
    "status": "PARTIAL_REFUND",
    "reference_transaction_token": "fc628826-2b0c-4764-880e-5768ec07a87b",
    "currency": "ARS",
    "message": "AUTORIZADA"
}

```

- 

**reference_transaction_token:** es el **external_intention_id** que se envía al crear la payment-request.
En el reporte de transacciones de Line es el **Id de operación**.

**Respuestas de Error:**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#respuestas-de-error)

- 

**400** **Bad Request**: Si faltan parámetros obligatorios o los parámetros son inválidos.
- 

**401** **Unauthorized**: Si las credenciales proporcionadas son incorrectas.
- 

**500** **Internal Server Error**: Si hay un error interno en el servidor.

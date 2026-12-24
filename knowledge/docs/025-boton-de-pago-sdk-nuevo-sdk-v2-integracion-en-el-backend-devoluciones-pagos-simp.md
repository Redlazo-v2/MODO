# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Devoluciones pagos simples

- URL: https://merchants.modo.com.ar/docs/06de9e0c-7507-4661-b4ee-b493a25184c4
- Título: Devoluciones pagos simples
- Actualizado: 2026-09-21T13:57:30.567Z

Los reembolsos proporcionan la posibilidad de devolver fondos a los clientes por transacciones previas. Esta funcionalidad está disponible en nuestra API de pagos para ecommerce. A continuación, se detallan los procedimientos y parámetros necesarios para realizar reembolsos.

ℹ️ **Importante:**

Todas las devoluciones/anulaciones deben realizarse por este flujo. Si la cancelación se gestiona por fuera de este circuito, MODO no recibe la actualización de estado y, en transacciones asociadas a promociones, el cashback no podrá anularse correctamente, dado que la operación continuará figurando como aprobada en MODO.

**Autenticación**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#autenticaci%C3%B3n)

Para acceder a esta API, se requiere autenticación mediante un token de acceso.

**Crear Reembolso**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#crear-reembolso)

**Endpoint**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#endpoint)

POST {{base_url}}/v2/payment-requests/{{payment_request_id}}/refund

**Parámetros de la solicitud**

****

****

****

****

| Parámetro | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| amount | float | ❌ | La cantidad de dinero a reembolsar.Si no se recibe, se realizará por el total de la compra.Un máximo de 13 caracteres, y de 2 decimales en caso de corresponder. |

ℹ️ **Importante:**

Al realizar un reembolso, ten en cuenta las siguientes consideraciones:

- 

El monto del reembolso no puede ser mayor que el valor total de la transacción original especificada en la intención de pago.
- 

El monto del reembolso debe estar redondeado a un máximo de dos decimales.
- 

La suma de todos los reembolsos asociados a una transacción no puede exceder el monto total de la transacción original.
- 

Es importante destacar que para el gateway Decidir, es posible realizar un reembolso total después de uno parcial. Sin embargo, esta funcionalidad NO está disponible para otros gateways. Si se desea realizar un reembolso total después de uno parcial en otros gateways, es necesario calcular la cantidad restante a reembolsar y enviarla como el nuevo amount en la solicitud.
- 

Mínimos para ejecutar devoluciones parciales:

  - 

Decidir, Decidir Plus y Line: $30.00
  - 

IPG: 0.01usd en ARS
  - 

Getnet: $8.00

- 

Plazos para ejecutar devoluciones parciales:

  - 

Getnet: D+1, es decir que se necesita esperar al otro día.
  - 

Para los demás gateways no hay restricciones.

- 

**Pagos con cuenta bancaria (**`payment_method: ACCOUNT`**):** el soporte de devoluciones parciales depende del adquirente que procesó el pago.

  - 

**Fiserv:** admite devolución total y parcial.
  - 

**Payway:** **solo admite devolución total.** Si se envía el campo `amount`, la solicitud se rechaza.

Si no se cumplen estas condiciones, se producirá un error al intentar procesar el reembolso.

**Ejemplo de cuerpo de solicitud de Devolución parcial**

```
{
    "amount": 250.15
}
```

**Ejemplo de solicitud de Devolución parcial con cURL**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#ejemplo-de-solicitud-con-curl)

A continuación se muestra un ejemplo de cómo realizar una solicitud de Reembolso parcial a la API utilizando cURL:

```
curl -X POST \
  https://merchants.preprod.playdigital.com.ar/v2/payment-requests/{{payment_request_id}}/refund \
  -H 'Content-Type: application/json' \
  -H 'User-Agent: <Merchant-Name>' \
  -H 'Authorization: Bearer <token-de-acceso>' \
  -d '{
    "amount": 250.15
}'
```

El valor `<Merchant-Name>` mostrado en los ejemplos es solo un placeholder. Debe reemplazarse por el **nombre real **del comercio. En caso de no enviar este header, la solicitud será rechazada como ya lo explicamos [acá](https://merchants.modo.com.ar/docs/85ff91ff-c7f0-4cca-912b-aea058f0eb98).

**Para devolución total, no enviar el campo “amount”.**

**Ejemplo de solicitud de Devolución total con cURL**[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#ejemplo-de-solicitud-con-curl)

```
curl -X POST \
  https://merchants.preprod.playdigital.com.ar/v2/payment-requests/{{payment_request_id}}/refund \
  -H 'Content-Type: application/json' \
  -H 'User-Agent: <Merchant-Name>' \
  -H 'Authorization: Bearer <token-de-acceso>' \
```

**Respuesta Exitosa gateway Decidir 2.0 y Decidir Plus.**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

```
{
    "amount": 30.5,
    "status": "PARTIAL_REFUND",
    "reference_transaction_token": "878dDbwjJ0pX2MfxTwf88nAnegs",
    "currency": "ARS",
    "message": "Succeeded!",
    "card_authorization_code": "009692",
    "ticket": "266",
    "tid": "465346733793203"
}
```

- 

**card_authorization_code:** número de autorización correspondiente a una transacción de cobro.
- 

**ticket**: número de ticket/cupón de la operación de la pasarela de pagos (gateway).
- 

**tid:** transaction ID propio de las marcas. Disponible para pagos devoluciones de pagos para las marcas Visa, Master y AMEX.

**Respuesta Exitosa gateway IPG.**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

```
{
    "amount": 40.5,
    "status": "PARTIAL_REFUND",
    "reference_transaction_token": "01KC9FWSTAW8Q74Z2BS7RF72W6",
    "currency": "ARS",
    "message": "Succeeded!",
    "card_authorization_code": "620660",
    "ticket": "0044",
    "batch_number": "001",
    "establishment_number": "00000014"
}
```

- 

**card_authorization_code:** número de autorización correspondiente a una transacción de cobro.
- 

**ticket**: número de ticket/cupón de la operación de la pasarela de pagos (gateway).
- 

**batch_number:** número de lote de la operación de la pasarela de pagos (gateway).
- 

**establishment_number:** número de comercio de la operación de la pasarela de pagos (gateway).

**Respuesta Exitosa gateway Getnet.**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

```
{
    "status": "REFUNDED",
    "reference_transaction_token": "4f199991-0b88-4253-9c4f-88bbfef92313",
    "currency": "ARS",
    "message": "Refund successful",
    "payment_id": "f520825d-0f92-4072-9910-687db54a76b5"
}
```

- 

**reference_transaction_token:** es el ID que se devolvió al generar la payment-request.
En el reporte de transacciones de Getnet es el **Cod. Transaccion Externo**.
- 

**payment_id:** es el **external_intention_id** que se envía al crear la payment-request.
En el reporte de transacciones de Getnet es el **Cod. de Transaccion**.

**Respuesta Exitosa gateway Line.**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

```
{
    "amount": 25,
    "status": "PARTIAL_REFUND",
    "reference_transaction_token": "878dDbwjJ0pX2MfxTwf88nAnegs",
    "currency": "ARS",
    "message": "Succeeded!"
}
```

- 

**reference_transaction_token:** es el **external_intention_id** que se envía al crear la payment-request.

**Respuestas de Error:**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#respuestas-de-error)

- 

**400** **Bad Request**: Si faltan parámetros obligatorios o los parámetros son inválidos.
- 

**401** **Unauthorized**: Si las credenciales proporcionadas son incorrectas.
- 

**422** **Unprocessable Entity**: Si la devolución no puede procesarse. Esto puede ocurrir cuando la payment request no se encuentra en un estado válido para ser devuelta, o cuando
el adquirente rechaza la operación.

**Ejemplo de respuesta de error 422**

```
{
  "status_code": 422,
  "message": "IPG refund denied: Invalid amount [13]", 
  "operation_error": "ACQUIRER_DENIED",
  "original_error_code": "50013: Invalid amount"
  }
```

**Detalle**

**status_code**: Código de estado HTTP de la respuesta.
**message**: Descripción del error devuelto por el sistema. Incluye el motivo del rechazo informado por el adquirente.
**operation_error**: Clasificación interna del error. Valor posible: ACQUIRER_DENIED (el adquirente rechazó la operación).
**original_error_code**: Código y descripción original del error devuelto por el adquirente.

- 

**500** **Internal Server Error**: Si hay un error interno en el servidor.

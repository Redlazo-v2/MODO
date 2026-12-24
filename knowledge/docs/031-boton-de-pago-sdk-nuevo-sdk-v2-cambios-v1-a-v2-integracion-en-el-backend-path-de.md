# Botón de Pago (sdk) / Nuevo SDK v2 / Cambios v1 a v2 / Integración en el Backend / Path de los servicios

- URL: https://merchants.modo.com.ar/docs/ed0d5c41-ffcd-4403-902e-bebdacc5f61c
- Título: Path de los servicios
- Actualizado: 2025-09-26T20:15:42.257Z

Las [base URL](https://merchants.modo.com.ar/docs/85ff91ff-c7f0-4cca-912b-aea058f0eb98) se mantienen igual, no así los path de todos los servicios.

### [Autenticación (token)](https://merchants.modo.com.ar/docs/ae9bf7c2-01cb-4107-9147-9649882bc5c0)

Cambia el path POST /merchants/middleman/token por el de /v2/stores/companies/token

A su vez sumamos un rate limit (10 hits en 10 minutos).

### [Creación de intención de pago (payment request)](https://merchants.modo.com.ar/docs/f6bc2e95-a4c3-47c4-8db9-de9d1e8d4024)

Cambia el path POST /merchants/ecommerce/payment-intention por /v2/payment-requests

Este cambio aplica para pagos simples, como distribuidos (split de pagos).

### [Obtener información de pago](https://merchants.modo.com.ar/docs/c92235e1-0632-44fe-b0b5-2080a491cbf7)

Cambia el path GET /merchants/ecommerce/payment-intention/{paymentIntentionId}/data por /v2/payment-requests/{{payment_request_id}}/data

A su vez sumamos un rate limit (600 hits cada 10 min).

### [Devoluciones](https://merchants.modo.com.ar/docs/06de9e0c-7507-4661-b4ee-b493a25184c4)

Cambia el path POST /merchants/ecommerce/payment-intention/{payment-intention-id}/refund por /v2/payment-requests/{{payment_request_id}}/refund

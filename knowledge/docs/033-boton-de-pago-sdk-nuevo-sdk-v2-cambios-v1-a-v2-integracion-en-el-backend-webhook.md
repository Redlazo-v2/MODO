# Botón de Pago (sdk) / Nuevo SDK v2 / Cambios v1 a v2 / Integración en el Backend / Webhooks

- URL: https://merchants.modo.com.ar/docs/075f800f-8c9a-4ab6-969d-1f44a7da9bee
- Título: Webhooks
- Actualizado: 2025-09-26T21:14:15.450Z

Se cambiaron las URLs para obtener el set de JWKs.

**Endpoint**

- 

Preproducción: [https://merchants.preprod.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json](https://merchants.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json)
- 

Producción: [https://merchants.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json](https://merchants.playdigital.com.ar/v2/payment-requests/.well-known/jwks.json)

Para los webhooks de pagos aceptados, se modificó el nombre del campo **realQuantity** a **real_quantity **ya que se normalizó todo lo que estaba en lower camel case a snake case.

Se sumaron algunos campos que hacen al detalle del pago. Podrás encontrar el detalle de los mismos [acá](https://merchants.modo.com.ar/docs/1dd1e5fc-b923-481e-b1d9-7d82f8ba4b00).

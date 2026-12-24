# Botón de Pago (sdk) / Nuevo SDK v2 / Promociones bancarias

- URL: https://merchants.modo.com.ar/docs/09a74366-29b0-4469-b553-fc40ddf8d623
- Título: Promociones bancarias
- Actualizado: 2025-11-11T17:22:22.311Z

Si tu tienda online aplica para promociones bancarias, es decir que mantenés una relación comercial con alguno de los bancos que conforma a MODO, entonces necesitás saber lo siguiente.

Las promociones bancarias pueden ser de financiación como de cashback, y pueden aplicar a todo tu sitio, como únicamente a determinadas categorías/condiciones comerciales que definas.

Si la promoción va a aplicar a todo tu sitio, deberías indicarle al banco que la misma sea segmentada por **Site ID**. El ID que vas a tener que compartirle al banco va a ser:

- 

Para gateways Decidir 2.0 y Decidir Plus: el **siteId** que le compartiste a MODO cuando solicitaste tus credenciales de integración.
- 

Para gateway IPG: el **store ID** que le compartiste a MODO cuando solicitaste tus credenciales de integración.

Si la promoción debe aplicar únicamente para ciertas categorías de productos o condiciones comerciales propias de tu tienda, primero vas a tener que poder generar payment-requests con diferentes cc_codes. Esto te lo explicamos en la sección [Condiciones comerciales y cuotas por categorías](https://merchants.modo.com.ar/docs/70ae99f7-4e22-4281-8b5e-2840f0ab0a3c).

Si podés generar payment-requests con diferentes cc_codes, entonces deberás indicarle al banco que la promoción sea segmentada por **Financing Online ID**. El ID que le vas a compartir al banco va a ser:

- 

La combinación del processor_code y el cc_code con el que vas a generar la payment-request para esa categoría de producto o condición comercial a la que aplica la promoción, siguiendo el formato **processor_code.cc_code.**

Si las promociones bancarias segmentadas por** Financing Online ID** las llevamos a un ejemplo, el mismo quedaría así:

La tienda Simba ofrece 12 cuotas sin interés para todos sus productos nacionales y  únicamente 3 cuotas sin interés para productos importados.

Banco X tiene un acuerdo comercial con la tienda Simba para que ofrezca 6 cuotas sin interés en todos sus productos importados.

La tienda Simba utiliza la siguiente configuración para generar sus payment-request:

- 

processor_code: P1010
- 

cc_codes:

  - 

3CSI-6CSI-9CSI-12CSI si en el carrito hay únicamente productos nacionales.
  - 

3CSI si en el carrito hay únicamente productos importados.

Tienda Simba le debería informar a Banco X que el Financing Online ID para cargar la promoción es P1010.3CSI.

De esta manera, cuando Tienda Simba genera payment-requests para carritos con productos importados, de base todos los usuarios van a poder pagar únicamente con 3 cuotas sin interés, pero aquellos que tengan tarjetas del Banco X van a poder pagar en 3 y 6 cuotas sin interés.

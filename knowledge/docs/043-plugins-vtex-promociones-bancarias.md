# Plugins / VTEX / Promociones bancarias

- URL: https://merchants.modo.com.ar/docs/c3866800-f1aa-4d1b-b5b3-2cabce448608
- Título: Promociones bancarias
- Actualizado: 2025-11-11T17:25:40.389Z

Si tu tienda online aplica para promociones bancarias, es decir que mantenés una relación comercial con alguno de los bancos que conforma a MODO, entonces necesitás saber lo siguiente.

Las promociones bancarias pueden ser de financiación como de cashback, y pueden aplicar a todo tu sitio, como únicamente a determinadas categorías/condiciones comerciales que definas.

Si la promoción va a aplicar a todo tu sitio, deberás indicarle al banco que la misma sea segmentada por **Site ID**. El ID que vas a tener que compartirle al banco va a ser:

- 

Para gateways Decidir 2.0 y Decidir Plus: el **siteId** que le compartiste a MODO cuando solicitaste tus credenciales de integración.
- 

Para gateway IPG: el **store ID** que le compartiste a MODO cuando solicitaste tus credenciales de integración.

Si la promoción debe aplicar únicamente para ciertas categorías de productos o condiciones comerciales propias de tu tienda, primero vas a tener que tener dado de alta más de un proveedor y condición de pago. Esto te lo explicamos en la sección [Condiciones comerciales y cuotas por categorías](https://merchants.modo.com.ar/docs/0f904422-be51-491e-9bd2-50533a7b90f0).

Si ya contas con más de una condición de pago dada de alta, entonces deberás indicarle al banco que la promoción sea segmentada por **Financing Online ID**. El ID que le vas a compartir al banco va a ser:

- 

La combinación del processor_code y el cc_code con el que configuraste el proveedor asociado a la condición de pago a la que aplica la promoción, siguiendo el formato **processor_code.cc_code.**

Si las promociones bancarias segmentadas por** Financing Online ID** las llevamos a un ejemplo, el mismo quedaría así:

La tienda Simba ofrece 12 cuotas sin interés para todos sus productos nacionales y  únicamente 3 cuotas sin interés para productos importados.

Banco X tiene un acuerdo comercial con la tienda Simba para que ofrezca 6 cuotas sin interés en todos sus productos importados.

La tienda Simba utiliza la siguiente configuración de proveedores y condiciones de pago:

- 

Proveedor MODO Productos Nacionales

  - 

processor_code.cc_code = P1000.3CSI-6CSI-12CSI
  - 

aplicada una condición comercial para que solo se muestre para Productos Nacionales.

- 

Proveedor MODO Productos Importados

  - 

processor_code.cc_code = P1000.3CSI
  - 

aplicada una condición comercial para que solo se muestre para Productos Importados.

Tienda Simba le debería informar a Banco X que el Financing Online ID para cargar la promoción es P1000.3CSI.

De esta manera, cuando un comprador de Tienda Simba elija MODO para abonar su carrito con productos importados, de base va a poder pagar únicamente con 3 cuotas sin interés, pero si tiene una tarjeta del Banco X va a poder pagar en 3 y 6 cuotas sin interés.

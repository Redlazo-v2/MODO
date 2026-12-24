# Plugins / Magento / Nueva v3.0.0 / Promociones bancarias

- URL: https://merchants.modo.com.ar/docs/aa6ed091-7b6e-4c09-b661-018b05f139d1
- Título: Promociones bancarias
- Actualizado: 2025-12-31T13:30:13.503Z

Si tu tienda online aplica para promociones bancarias, es decir que mantenés una relación comercial con alguno de los bancos que conforma a MODO, entonces necesitás saber lo siguiente.

Las promociones bancarias pueden ser de financiación como de cashback, y pueden aplicar a todo tu sitio, como únicamente a determinadas categorías/condiciones comerciales que definas.

Si la promoción va a aplicar a todo tu sitio, deberás indicarle al banco que la misma sea segmentada por **Site ID**. El ID que vas a tener que compartirle al banco va a ser:

- 

Para gateways Decidir 2.0 y Decidir Plus: el **siteId** que le compartiste a MODO cuando solicitaste tus credenciales de integración.
- 

Para gateway IPG: el **store ID** que le compartiste a MODO cuando solicitaste tus credenciales de integración.

Si la promoción debe aplicar únicamente para ciertas categorías de productos o condiciones comerciales propias de tu tienda, primero vas a tener que tener dado de alta más de una condición comercial. Esto te lo explicamos en la sección [Condiciones comerciales y cuotas por categorías](https://merchants.modo.com.ar/docs/4eac72eb-f77a-4f55-99d0-fffcf2691321).

Si ya contas con más de una condición de pago dada de alta, entonces deberás indicarle al banco que la promoción sea segmentada por **Financing Online ID**. El ID que le vas a compartir al banco va a ser:

- 

La combinación del Processor Code y el Cc Code con el que configuraste la condición comercial a la que aplica la promoción, siguiendo el formato **processor_code.cc_code.**

 

Si las promociones bancarias segmentadas por** Financing Online ID** las llevamos a un ejemplo, el mismo quedaría así:

La tienda Simba ofrece 12 cuotas sin interés para todos sus productos nacionales y  únicamente 3 cuotas sin interés para productos importados.

Banco X tiene un acuerdo comercial con la tienda Simba para que ofrezca 6 cuotas sin interés en todos sus productos importados.

La tienda Simba utiliza la siguiente configuración de condiciones comerciales:

- 

Condición comercial Productos Nacionales

  - 

Processor Code = P1010
  - 

Cc Code = 3CSI-6CSI-9CSI-12CSI
  - 

financiación disponible para todos los usuarios: 3, 6, 9 y 12 CSI.
  - 

configurada para la categoría de Productos Nacionales.

 

- 

Condición comercial Productos Importados

  - 

Processor Code = P1010
  - 

Cc Code = 3CSI
  - 

financiación disponible para todos los usuarios: 3 CSI.
  - 

configurada para la categoría de Productos Importados.

Tienda Simba le debería informar a Banco X que el Financing Online ID para cargar la promoción es P1010.3CSI.

De esta manera, cuando un comprador de Tienda Simba elija MODO para abonar su carrito con productos importados, de base va a poder pagar únicamente con 3 cuotas sin interés, pero si tiene una tarjeta del Banco X va a poder pagar en 3 y 6 cuotas sin interés.

# Botón de Pago (sdk) / Nuevo SDK v2 / Condiciones comerciales y cuotas por categorías

- URL: https://merchants.modo.com.ar/docs/70ae99f7-4e22-4281-8b5e-2840f0ab0a3c
- Título: Condiciones comerciales y cuotas por categorías
- Actualizado: 2025-11-10T21:17:52.067Z

Si querés ofrecer distintas opciones de cuotas según categoría de productos o condiciones comerciales propias de tu tienda, deberás enviarnos en cada payment-request el cc_code correspondiente.

Por ejemplo, si en tu sitio tenés 12 cuotas sin interés para todos tus productos nacionales y querés ofrecer únicamente 3 cuotas sin interés para productos importados, vas a tener que evaluar los productos en tu carrito y definir con qué cc_code generar la payment-request.

Si en el carrito hay únicamente productos nacionales, deberás generar la payment-request con el cc_code 3CSI-6CSI-9CSI-12CSI.

Si en el carrito hay únicamente productos importados, deberás generar la payment-request con el cc_code 3CSI.

Ahora bien, si el carrito tiene productos nacionales como importados, vas a tener que definir qué hacer en estos casos. Cada tienda tiene su propia definición.

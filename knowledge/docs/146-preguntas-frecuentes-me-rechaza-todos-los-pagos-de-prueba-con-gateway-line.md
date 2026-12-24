# Preguntas frecuentes / Me rechaza todos los pagos de prueba con gateway Line

- URL: https://merchants.modo.com.ar/docs/18e62dc3-8b90-4b0f-98ae-7c38afc6566b
- Título: Me rechaza todos los pagos de prueba con gateway Line
- Actualizado: 2025-07-07T18:03:31.666Z

Recordá que para hacer pagos de prueba con un **processor_code** asociado al gateway **Line**, el monto mínimo para cada cuota debe ser siempre mayor o igual a $100.

El monto de cada cuota no es lo mismo que el monto total. Si queremos probar un pago de 3 cuotas sin interés, entonces el monto a pagar debería ser $300 para que cada cuota tenga un monto igual o mayor a $100.

Con esto nos referimos a que:

Si es un pago simple, y quiero hacer un pago en 1 cuota, entonces el campo **amount** de la **payment request** debe ser igual o mayor a $100.

Si es un pago simple, y quiero hacer un pago en 3 cuotas, entonces el campo **amount** de la **payment request **debe ser igual o mayor a $300.

Si es un split de pago, y quiero hacer un pago en 1 cuota, entonces el campo **amount** de la **payment request **debe ser igual o mayor a $200, y el campo **amount** de cada uno de los **sub_payments** igual o mayor a $100.

Si es un split de pago, y quiero hacer un pago en 3 cuotas, entonces el campo **amount** de la **payment request **debe ser igual o mayor a $600, y el campo **amount** de cada uno de los **sub_payments** igual o mayor a $300.

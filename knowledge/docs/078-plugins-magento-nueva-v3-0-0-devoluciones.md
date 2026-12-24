# Plugins / Magento / Nueva v3.0.0 / Devoluciones

- URL: https://merchants.modo.com.ar/docs/d03fad7a-8ec5-4ee5-a9d3-2ca983b8fe3d
- Título: Devoluciones
- Actualizado: 2025-12-31T13:30:04.101Z

Este feature está desacoplado de la generación de Credit Memos, por lo que las mismas no se van a generar de forma automática.

Para ejecutar una devolución seguir los siguientes pasos:

Desde el backoffice de **Magento** dirígete a **Sales > Orders**.
![FOTO 1.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044713048/FOTO%201.png?version=1&modificationDate=1753219478393&cacheVersion=1&api=v2&width=314&height=312)

Y posteriormente podrás visualizar todas las órdenes recibidas.
![FOTO 2.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044713048/FOTO%202.png?version=1&modificationDate=1753219478151&cacheVersion=1&api=v2&width=760&height=256)

Presioná sobre el **View** de la orden sobre la que querés efectuar la devolución
![FOTO 3.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044713048/FOTO%203.png?version=1&modificationDate=1753219478150&cacheVersion=1&api=v2&width=760&height=261)

Dentro de la orden hacer click en **Refund.**
![FOTO 4.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044713048/FOTO%204.png?version=1&modificationDate=1753219478150&cacheVersion=1&api=v2&width=450&height=385)

Ingresá el monto a devolver y hace click en **Procesar Reembolso**.

 
![content.emoticon.error](/wiki/s/-1837279859/6452/e2c815aeeb95c2ef95f9c1f02af6490cb996c466/_/images/icons/emoticons/72/26a0.png)
 **Nota:** de ingresar el valor máximo disponible para reembolsar, se generará un reembolso total.

En caso de ingresar un monto inferior, se generará un reembolso parcial. De volver a ejecutar otro reembolso sobre esta misma orden, solo te permitirá hacerlo por el resto disponible a reembolsar. Si este nuevo reembolso es por el resto disponible por reembolsar, la orden quedará con el estado de reembolso total.

![content.emoticon.error](/wiki/s/-1837279859/6452/e2c815aeeb95c2ef95f9c1f02af6490cb996c466/_/images/icons/emoticons/72/26a0.png)
 **Importante**:

Todas las devoluciones/anulaciones deben realizarse por este flujo. Si la cancelación se gestiona por fuera de este circuito, MODO no recibe la actualización de estado y, en transacciones asociadas a promociones, el cashback no podrá anularse correctamente, dado que la operación continuará figurando como aprobada en MODO.

![content.emoticon.error](/wiki/s/-1837279859/6452/e2c815aeeb95c2ef95f9c1f02af6490cb996c466/_/images/icons/emoticons/72/26a0.png)
 **Importante**:

Para validar si efectivamente se curso la devolución, lo podés hacer a través del portal del gateway que estés utilizando. Podrás encontrar los links a los mismos en la sección **Ver transacciones cobradas con MODO**

Si te arroja error al hacer una devolución, deberás contactar a soporte del gateway.

Dentro del detalle de la orden, podrás ver el historial de todas las devoluciones realizadas, así como información importante que devuelve el gateway de pago para la conciliación.

Dentro de la orden, dirigite a la sección **Order View > Transactions**.
![image-20260115-215640.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044713048/image-20260115-215640.png?version=1&modificationDate=1768514203093&cacheVersion=1&api=v2&width=760&height=261)

Elegí la transacción sobre la que necesitas conocer el detalle de los campos devuelto por el gateway.
![image-20260115-215704.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044713048/image-20260115-215704.png?version=1&modificationDate=1768514226699&cacheVersion=1&api=v2&width=646&height=242)

**Si el pago fue cursado con gateway Decidir 2.0 y Decidir Plus, la información disponible para una devolución es la siguiente:**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)[**​**](https://merchants.modo.com.ar/docs/api/pagos/reembolsos#respuesta-exitosa)

- 

**card_authorization_code:** Número de autorización correspondiente a una transacción de cobro.
- 

**ticket**: Número de ticket/cupón de la operación de la pasarela de pagos (gateway).
- 

**tid:** transaction ID propio de las marcas. Disponible para devoluciones de pagos para las marcas Visa, Master y AMEX.

**Si el pago fue cursado con gateway IPG, la información disponible para una devolución es la siguiente:**

- 

**card_authorization_code:** Número de autorización correspondiente a una transacción de cobro.
- 

**ticket**: Número de ticket/cupón de la operación de la pasarela de pagos (gateway).
- 

**batch_number:** número de lote de la operación de la pasarela de pagos (gateway).
- 

**establishment_number:** número de comercio de la operación de la pasarela de pagos (gateway).

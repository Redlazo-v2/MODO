# Plugins / Magento / Hasta v2.4.5 Deprecado / Devoluciones

- URL: https://merchants.modo.com.ar/docs/3098cdc8-71b2-4906-94cc-8e3a4af62a0e
- Título: Devoluciones
- Actualizado: 2025-12-31T12:38:47.924Z

Este nuevo feature está disponible a partir de la versión 2.4 del plugin. El mismo está desacoplado de la generación de Credit Memos, por lo que las mismas no se van a generar de forma automática.

Para ejecutar una devolución seguir los siguientes pasos:

Desde el backoffice de **Magento** dirígete a **Sales > Orders**.

![FOTO 1.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5634424857/FOTO%201.png?version=1&modificationDate=1747832567546&cacheVersion=1&api=v2&width=314&height=312)

Y posteriormente podrás visualizar todas las órdenes recibidas.

![FOTO 2.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5634424857/FOTO%202.png?version=1&modificationDate=1747832593334&cacheVersion=1&api=v2&width=760&height=256)

Presioná sobre el **View** de la orden sobre la que querés efectuar la devolución

![FOTO 3.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5634424857/FOTO%203.png?version=1&modificationDate=1747832608273&cacheVersion=1&api=v2&width=760&height=261)

Dentro de la orden hacer click en **Refund.**

![FOTO 4.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5634424857/FOTO%204.png?version=1&modificationDate=1747832620339&cacheVersion=1&api=v2&width=450&height=385)

Ingresá el monto a devolver y hace click en **Procesar Reembolso**.

 

⚠️ **Nota:** de ingresar el valor máximo disponible para reembolsar, se generará un reembolso total.

En caso de ingresar un monto inferior, se generará un reembolso parcial. De volver a ejecutar otro reembolso sobre esta misma orden, solo te permitirá hacerlo por el resto disponible a reembolsar. Si este nuevo reembolso es por el resto disponible por reembolsar, la orden quedará con el estado de reembolso total.

⚠️ **Importante**:

Para validar si efectivamente se curso la devolución, lo podés hacer a través del portal del gateway que estés utilizando. Podrás encontrar los links a los mismos en la sección **Ver transacciones cobradas con MODO**

Si te arroja error al hacer una devolución, deberás contactar a soporte del gateway.

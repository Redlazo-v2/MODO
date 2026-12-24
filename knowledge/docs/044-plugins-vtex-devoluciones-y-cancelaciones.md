# Plugins / VTEX / Devoluciones y Cancelaciones

- URL: https://merchants.modo.com.ar/docs/0d9fd728-d897-4c0d-99c7-0a297e229889
- Título: Devoluciones y Cancelaciones
- Actualizado: 2026-02-24T21:12:51.118Z

El plugin VTEX integrado con MODO facilita el proceso de cancelación y devolución de pedidos en tu tienda online. Cuando se realiza una cancelación o devolución, ya sea a través de la interfaz de usuario de VTEX o mediante la API*, el reembolso correspondiente se ejecuta automáticamente por parte de MODO en el Gateway que corresponda.

ℹ️ **Nota:**

Para integraciones vía API con VTEX, es necesario realizar la captura del pago antes de procesar el reembolso. Esto se debe a que MODO no trabaja con pagos en dos pasos. Por lo tanto, asegúrate de seguir el flujo adecuado.

Primero, sobre la captura del pago (podés consultar en [settlement-request](https://developers.vtex.com/docs/api-reference/payments-gateway-api#post-/api/pvt/transactions/-transactionId-/settlement-request)) y luego, sobre el proceso de reembolso (podés consultar en [refunding-reques](https://developers.vtex.com/docs/api-reference/payments-gateway-api?endpoint=post-/api/pvt/transactions/-transactionId-/refunding-request)t). De esta manera, se garantiza un flujo de reembolso efectivo y sin problemas.

ℹ️ **Importante:**

Todas las devoluciones/anulaciones deben realizarse por este flujo. Si la cancelación se gestiona por fuera de este circuito, MODO no recibe la actualización de estado y, en transacciones asociadas a promociones, el cashback no podrá anularse correctamente, dado que la operación continuará figurando como aprobada en MODO.

**Funcionamiento**

Cuando se realiza una cancelación o devolución de un pedido en la plataforma VTEX, el plugin se comunica con MODO para procesar el reembolso asociado. MODO identifica el Gateway utilizado para la transacción original y ejecuta automáticamente el reembolso correspondiente según las políticas y configuraciones establecidas.

**Características**

- 

Automatización de reembolsos: Una vez que se realiza la cancelación o devolución en VTEX, MODO procesa automáticamente el reembolso en el Gateway correspondiente.
- 

Integración transparente: La integración entre VTEX y MODO garantiza una experiencia fluida y sin complicaciones para los usuarios finales.
- 

Gestión centralizada: Todos los reembolsos se gestionan de forma centralizada a través de MODO, lo que simplifica la administración y el seguimiento.

**Ejemplo Cancelación de pedido**

1. 

**Selección del pedido:** El usuario selecciona el pedido que desea cancelar.

![Selección del Pedido](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXfEg6f0lGvEOG3FuSGcgo1P2XQ8rCykRiVZ0mx21zOGS-w4WtiAIa2l0CsA6uO4QLcLipEQD0T3BdnQhygrAMAuxA63o3w0rA0WyR2uXBAFRoWvlA8xgVSisDtFxsaHcASUt8vspY-PAr6vKZKuSEwGRjrV%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919369976&cacheVersion=1&api=v2&width=852&height=497)

1. 

**Inicio del Proceso de cancelación:** Desde el panel de administración de pedidos, el usuario inicia el proceso de cancelación para el pedido seleccionado.

![cancelación](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXePYd4BIMprg7iKlgLSOkDuqefS1JmUrkVa7PwvgT3aryULexrN-TuZA3Sh1qs_SsTlgF17iSKDGLdV68K6se0Sp8IbqoVDK35ckFtjRZ0c4KwpizSXfqdJf6pJDW6ztXugdP3vXI6_5VBoLCWoPLNJIy8G%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919370019&cacheVersion=1&api=v2&width=852&height=439)

1. 

**Confirmación de la cancelación:** Se debe confirmar la cancelación del pedido

![Confirmación de la Cancelación](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXd-i8pzTuyVlpJVeEi4P0L7zbG-eA-aLJvlAwvibr89OZ5UT_PhcWTy-WIliSXebwiYzuF2YWBfi24CIxRKUbsFaymHqTBUojD0uRIJA0i5Ryswm9-M4gOEGuS7NFPZ-wKDw7UIBKSXI2VmcxmSbHhO9kl1%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919370053&cacheVersion=1&api=v2&width=888&height=500)

1. 

**Comunicación con MODO:** El plugin VTEX comunica automáticamente la solicitud de cancelación a MODO. Esto se puede ver en el menú **Transacciones**. Se debe seleccionar la transacción cancelada y se podrá ver en la sección **EVENTOS DE LA TRANSACCIÓN**. Al ver el OK marcado en la imagen se puede interpretar que el proceso finalizó con éxito.

![Comunicación con MODO](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXcpu8PSuR3XOOjflsb3Al1WqzCXQoNo0-rNziQ23JiBqWFU437G0GCVdkdiXySMkRQxqUwUOI5-5fjQVbICkl_W-l1c6OBXJsgde3S42iXdJHbXnbMR1pD8DU5jt8KwoinSLztpLECGapELVPnPtrgYmu3P%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919370074&cacheVersion=1&api=v2&width=968&height=549)

**Ejemplo Devolución total o parcial de pedido**

1. 

**Selección del pedido:** El usuario selecciona el pedido sobre el que desea realizar una devolución. El mismo debe estar en estado facturado.

![Selección del Pedido](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXf79c_wVq8PBqDmqoaP1sNNF5f9YS7gCuvssvOolm4AnjhG5hPm4ANZJppVWxg6zukAcUxHxM_8uOOYqJVXGwa_pSUSHn4PFcnC0azzllLbex37UawoGMBZw2juDwB83QTvOZO8sAdr8eHIXQOZSenCOuY%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919370094&cacheVersion=1&api=v2&width=954&height=539)

1. 

**Inicio del proceso de devolución:** Desde el panel de administración de pedidos, el usuario inicia el proceso de devolución para el pedido seleccionado.

![cancelación](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXdCu_3ShZgD5o3yHlIzXVkEb_zJP7hTEPmBZQgoYAqc7M-6sOUN1V9fL2H4LJjziw31M3dF5RPWtTbVl2w_tdd2Bwkc7CHgC5vMVSBXGDuuAeabqAMIY8nazxAJMekf46NLT9jMGbl71ulbbXLIe11GBRI%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919370114&cacheVersion=1&api=v2&width=986&height=555)

1. 

**Confirmación de la devolución:** Se solicita al usuario que confirme la devolución del pedido.

![Confirmación de la Devolución](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXdEflteeeobN8kSur1wYcQMAbTrkyy6xFUdsTGZlTrt1KgUqObuqmoHpGhpv_s5eIZ81A0_XdedjGbMFe1ZLIIupSRsRsbCa0HcasMoFIStAyE5zY3qRVHyAqsT91f0pPpde9qKfVlhRnK021eaDOSa05TV%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919370136&cacheVersion=1&api=v2&width=996&height=478)

1. 

**Comunicación con MODO:** El plugin VTEX comunica automáticamente la solicitud de devolución a MODO. Esto se puede visualizar en el menú **Transacciones**: se debe seleccionar la transacción cancelada y se podrá observar en la sección **EVENTOS DE LA TRANSACCIÓN**. Al ver el **OK** y/o **“Message”: “Successfully refunded**” seleccionado significa que el proceso finalizó con éxito.

![Comunicación con MODO](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451186186/AD_4nXdscslj8s6G2QUL7j32-0NUrkppVnrTMP8S5a7RUyiHAzxF8Dc80C6edDWOon7TxRGzFJBRmZrUBTZB4IFMwSgsUzdzUh1VzSOZ-CMZKfdz6CA2WAiZybkwMrzDHxsxZPT28hTZFtoDFM7OWe9Dq3hOt0k%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919370158&cacheVersion=1&api=v2&width=945&height=551)

ℹ️ **Nota:** los tiempos de procesamiento y la disponibilidad de fondos pueden variar según el aceptador y el método de pago utilizado.

Con el plugin VTEX integrado con MODO, podés ofrecer una experiencia de compra segura y confiable para tus clientes, con la tranquilidad de que los reembolsos se gestionan de manera automática y eficiente.

ℹ️ **Importante:**

Para validar si efectivamente se curso la devolución, lo podés hacer a través del portal del gateway que estés utilizando. Podrás encontrar los links a los mismos en la sección [**Ver transacciones cobradas con MODO**](https://merchants.modo.com.ar/docs/4aa5db4d-2cb1-400e-9b09-e0ef47f16b4c)

Si te arroja error al hacer una devolución, deberás contactar a soporte del gateway.

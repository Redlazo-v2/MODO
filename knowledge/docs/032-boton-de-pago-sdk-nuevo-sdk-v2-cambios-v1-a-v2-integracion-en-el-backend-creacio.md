# Botón de Pago (sdk) / Nuevo SDK v2 / Cambios v1 a v2 / Integración en el Backend / Creación de intención de pago (payment request)

- URL: https://merchants.modo.com.ar/docs/d4c517ad-e1cb-409c-8f9c-8bd3302e6ab6
- Título: Creación de intención de pago (payment request)
- Actualizado: 2026-02-04T18:38:34.108Z

Se deprecó el campo **storeId** y se lo reemplazó por los campos **processor_code** y **cc_code**.

El **processor_code** es es el identificador que contiene la configuración del gateway de pago que permite que se procese la transacción de forma correcta.

El **cc_code** es el identificador que contiene la configuración de cuotas que el usuario va a ver dentro del flujo de pago al momento de escanear el QR.

El **storeId** tenía acoplada la configuración del gateway de pagos y de la financiación.

Se sumó el campo **webhook_notification** para que nos puedan indicar para cada pago, dónde hacer la notificación via webhook.

Se deprecó el campo **quantity**.

También se sumaron los objetos no obligatorios, **customer**, **shipping_address** e **items**, para que puedan incluir datos relevantes sobre la transacción para optimizar el procesamiento de cada pago, adaptándolo mejor al contexto de cada operación.

El campo **productName** se lo reemplazó por el de **description**, el campo **price** por el de **amount**, el. campo **externalIntentionId** por el de **external_intention_id**, y el campo **expirationDate** por el de **expiration_date**.

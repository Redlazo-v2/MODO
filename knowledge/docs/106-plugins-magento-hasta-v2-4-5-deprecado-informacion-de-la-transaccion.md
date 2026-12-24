# Plugins / Magento / Hasta v2.4.5 Deprecado / Información de la transacción

- URL: https://merchants.modo.com.ar/docs/d6add617-62de-4193-8d7d-ef39cb4afec8
- Título: Información de la transacción
- Actualizado: 2025-12-31T12:38:42.439Z

## **Visualización de la orden**[**​**](https://merchants.modo.com.ar/docs/tiendanube-flujo-del-administrador#visualizaci%C3%B3n-de-la-orden)

Desde el backoffice de **Magento** dirígete a **Sales > Orders**.
![imagen](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5452529683/AD_4nXd0DmPEs6DvMEfuQVK9FXgdu2gICRLB0SX1J1zezlVkzjY0MYFB9zZ2lDXA8Q_SLWoptcYFhdWMsuA_FndsfoiKVHAuJ7Y9McHZISO6bK3RL0TBGAQwK0VlMCFxxVn3qpE2IBotgornUGYjRyXtOYqs-C5p%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730924417133&cacheVersion=1&api=v2&width=862&height=405)

Y posteriormente podrás visualizar todas las órdenes recibidas.
![imagen](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5452529683/AD_4nXctk08p1oD8RsHBvMh6kRGMaSwcI6lWJTsaFYdRzcc6YCsF71Y83p0ljCKwW7-be4PWiHXuBppkQkDQ7lAyjlv0BpEw0tjv_6e7pJrjNS3RN4YH-QM1B26c4fg3Ti_Q-VfmaN9Y6eZl_HtjFg72CH5acKkE%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730924417172&cacheVersion=1&api=v2&width=900&height=433)

En la columna **Status** podrás ver el último estado de la orden.

## **Visualización de detalle de la orden**[**​**](https://merchants.modo.com.ar/docs/tiendanube-flujo-del-administrador#visualizaci%C3%B3n-de-detalle-de-la-orden)

Presionando sobre la orden que deseas visualizar, podrás ver el detalle de la misma.

Una vez que ingreses al detalle de la orden, podrás ver la siguiente información:

![imagen](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5452529683/AD_4nXfIkwjIRmxEMtT6MipIzpChjlNMgWdDxlxrKN20lpM_dGYrsvRY1PALM_0UWBTAujM_Jfiuv-bHUp7N7nh_Pn3hSYF4z_cYKo1-Nzu8aoMvZk4KEuOv1crededG3MviGsC0urgoIzs2xQQvYBEGhnAdbl-o%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730924417203&cacheVersion=1&api=v2&width=880&height=433)

**Payment Information**

- 

method_title: por defecto siempre va a decir “MODO - Paga en un click con la app de MODO”
- 

modo_payment_id: es el ID de pago con el que MODO identifica ese pago
- 

modo_storeid: es el STORE ID de MODO con el que se cursó la transacción
- 

modo_condition: es el nombre de la condición comercial con el que se cursó la transacción. Se obtiene del campo Title.
- 

modo_external_intention_id: coincide con el ID de la orden y es el dato con el que MODO identifica a la transacción en todo el flujo de pago 
- 

modo_status: estados por el cual transita la intención de pago en MODO. Estos pueden ser:

****

****

| Status | Detalle |
| --- | --- |
| CREATED | Intención de pago creada |
| SCANNED | QR escaneado |
| PROCESSING | Esperando pago del usuario |
| ACCEPTED | Pago efectuado exitosamente |
| REJECTED | Pago rechazado |

- 

modo_amount: es el monto que el usuario abonó en MODO. Puede ser superior al monto de la orden si es que el mismo eligió financiación con intereses
- 

modo_payer: nombre y apellido del usuario pagador
- 

modo_dni: dni del usuario pagador
- 

modo_cardtype: tipo de tarjeta utilizada. Puede ser débito o crédito
- 

modo_cardcode: código de autorización de tarjeta. Generado por el banco emisor para validar una tarjeta de crédito 
- 

modo_issuer: marca de la tarjeta
- 

modo_bank: banco emisor de la tarjeta
- 

modo_bin: primeros 6 dígitos de la tarjeta
- 

modo_lastdigit: últimos 4 dígitos de la tarjeta
- 

modo_instalmentq: proporciona información sobre cómo se ha distribuido un pago en cuotas reales durante el procesamiento. Si el valor es 1, significa que el pago se procesó como un único cargo sin cuotas. Si el valor es mayor, indica que el pago se dividió en la cantidad especificada de cuotas reales.
- 

modo_installmentcode: es el valor de cuota que se envía al aceptador en el campo installments para procesar correctamente los pagos con financiación, teniendo en cuenta que para los planes cuota Simple se envían los mismos códigos de cuota que se utilizan en las terminales.

******

******

| Plan Cuota Simple | Opción en terminal |
| --- | --- |
| 3 | 13 |
| 6 | 16 |

- 

modo_ticket: número de ticket/cupón de la operación de la pasarela de pagos (gateway)
- 

modo_payment_recipient: es el identificador brindado por el gateway de pago donde se cursó la transacción.

![imagen](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5452529683/AD_4nXf7p4U68kQu_3ZEZ7ERa-lrGsEQpsD7ezVFYnchx23Qz9WW2ATUijimyBhas2JQ4JkF03DZn4rM7Brigo7G7Hf90dgBAm-17nvEJGzs6WbUHVMRGps-e0IIrCV12EwEc4fHz7QT18Zk_K_8mqZlecjtqZd2%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730924417227&cacheVersion=1&api=v2&width=904&height=445)

**Order Totals**

- 

Subtotal: monto de la orden. Resulta de la sumatoria de todos los productos
- 

Shipping & Handling: costo de envío
- 

Interes: valor de los intereses a pagar por el usuario por el tipo de financiación elegida en MODO
- 

Grand Total: sumatoria de los 3 conceptos anteriores
- 

Total Paid: total abonado por el usuario
- 

Total Refunded: monto reembolsado de la orden

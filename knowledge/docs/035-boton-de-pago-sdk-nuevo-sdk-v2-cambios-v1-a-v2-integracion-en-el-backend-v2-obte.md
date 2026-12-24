# Botón de Pago (sdk) / Nuevo SDK v2 / Cambios v1 a v2 / Integración en el Backend / V2 Obtener información de pago

- URL: https://merchants.modo.com.ar/docs/1e7ac676-78df-4410-a2b9-be7733732192
- Título: V2 Obtener información de pago
- Actualizado: 2026-01-28T18:17:41.028Z

Esta API REST permite a los comercios electrónicos obtener información sobre un pago en caso de haber tenido problemas en la notificación vía webhook.

ℹ️ **Notas:**

- 

Este servicio tiene implementado un **rate limit** que no permite más de 600 pegadas por cada 10 minutos. Insistimos en que hagan una correcta implementación de los webhooks para no abusar de este recurso.
- 

Solo se pueden consultar los pagos con estado aprobado, rechazado y devuelto parcial y/o totalmente.

**Autenticación**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/obtencion-informacion-de-pago#autenticaci%C3%B3n)

Para** **acceder a esta API, se requiere autenticación mediante un token de acceso.

**Obtención información de pago por paymentIntentionId**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/obtencion-informacion-de-pago#endpoint-por-paymentintentionid)

GET {{base_url}}/v2/payment-requests/{{payment_request_id}}/data

**Parámetros de la solicitud**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/obtencion-informacion-de-pago#par%C3%A1metros-de-la-solicitud-1)

****

****

****

****

| Parámetro | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| payment_request_id | string | ✅ | ID de la payment request (creación de intención de pago) |

**Ejemplo de Solicitud con cURL**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/obtencion-informacion-de-pago#ejemplo-de-solicitud-con-curl-1)

A continuación se muestra un ejemplo de cómo realizar una solicitud a la API utilizando cURL:

```
curl -X GET \
  https://merchants.preprod.playdigital.com.ar/v2/payment-requests/{{payment_request_id}}/data \
  -H 'User-Agent: <Merchant-Name>' \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <token-de-acceso>' \
```

El valor `<Merchant-Name>` mostrado en los ejemplos es solo un placeholder. Debe reemplazarse por el **nombre real **del comercio. En caso de no enviar este header, la solicitud será rechazada como ya lo explicamos [acá](https://merchants.modo.com.ar/docs/85ff91ff-c7f0-4cca-912b-aea058f0eb98).

**Respuesta Exitosa**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/obtencion-informacion-de-pago#respuesta-exitosa)

Código de estado: **200** Ok.

Cuerpo de la respuesta para un pago aprobado con Tarjeta:

```
{
    "id": "fe526551-c331-4060-b4ca-e0c3ada545d8",
    "qr": "example.qr",
    "status": "PARTIAL_REFUND",
    "deeplink": "https://www.preprod.modo.com.ar/pagar/",
    "created_at": "2025-12-12T17:00:19.392Z",
    "expiration_at": 600000,
    "expiration_date": "2025-12-12T17:10:19.393Z",
    "sub_payments": null,
    "transaction_data": {
        "created_at": "2025-12-12T17:00:39.236Z",
        "updated_at": "2025-12-12T17:00:39.236Z",
        "deleted_at": null,
        "id": "2440561f-d290-421a-a52b-d6e7e1e31da5",
        "payment_request_id": "fe526551-c331-4060-b4ca-e0c3ada545d8",
        "transaction_token": "01KC9R3QVKT8J1Y0PEEENANAZ6",
        "reference_code": "QRYT7ZD0",
        "gateway_transaction_id": "84638439236",
        "first_name": "Lucas",
        "last_name": "Barale",
        "dni": "38784087",
        "payment_method": "CARD",
        "payment_method_detail": {
            "bin": "516585",
            "type": "CREDIT",
            "bank_name": "BBVA",
            "issuer_name": "master",
            "last_digits": "0008"
        },
        "operation_error": {
            "original_error": "INVALID_MERCHANT",
            "message": "3 | invalid_card: COMERCIO INVALIDO",
            "original_error_code": "3 | invalid_card: COMERCIO INVALIDO"
        },
        "ticket": "0046",
        "card_authorization_code": "844728",
        "paid_at": "2025-12-12T17:00:39.007Z",
        "status": "APPROVED",
        "rewards": [
            {
                "slug": "12-csi-ptmo",
                "title": "12 CSI PTMO",
                "promotion_id": "30de28c4-cf35-4ba7-913c-62f25fd5a8a8",
                "calculated_cap": 0,
                "total_reward_amount": 20
            }
        ],
        "installments": {
            "cft": 0,
            "amount": 33.33,
            "quantity": 13,
            "real_quantity": 3
        },
        "sub_payments": null,
        "amount": "100.000",
        "payment_recipient": "5922100701",
        "applied_smart_routing": null,
        "tid": null,
        "batch_number": "001",
        "establishment_number": "00000014"
    },
    "transactions": [
        {
            "transaction_token": "01KC9R3QVKT8J1Y0PEEENANAZ6",
            "reference_code": "QRYT7ZD0",
            "gateway_transaction_id": "84638439236",
            "first_name": "Lucas",
            "last_name": "Barale",
            "dni": "38784087",
            "payment_method": "CARD",
            "payment_method_detail": {
                "bin": "516585",
                "type": "CREDIT",
                "bank_name": "BBVA",
                "issuer_name": "master",
                "last_digits": "0008"
            },
            "operation_error": {
                "original_error": "INVALID_MERCHANT",
                "message": "3 | invalid_card: COMERCIO INVALIDO",
                "original_error_code": "3 | invalid_card: COMERCIO INVALIDO"
            },
            "ticket": "0046",
            "card_authorization_code": "844728",
            "paid_at": "2025-12-12T17:00:39.007Z",
            "status": "APPROVED",
            "rewards": [
                {
                    "slug": "12-csi-ptmo",
                    "title": "12 CSI PTMO",
                    "promotion_id": "30de28c4-cf35-4ba7-913c-62f25fd5a8a8",
                    "calculated_cap": 0,
                    "total_reward_amount": 20
                }
            ],
            "installments": {
                "cft": 0,
                "amount": 33.33,
                "quantity": 13,
                "real_quantity": 3
            },
            "amount": "100.000",
            "payment_recipient": "5922100701",
            "batch_number": "001",
            "establishment_number": "00000014"
        },
        {
            "transaction_token": "01KC9R4FWYJK4X0P9FJENT9AZF",
            "gateway_transaction_id": "84638439237",
            "ticket": "0047",
            "card_authorization_code": "487304",
            "paid_at": "2025-12-12T17:01:01.000Z",
            "status": "PARTIAL_REFUND",
            "amount": "40.500",
            "batch_number": "001",
            "establishment_number": "00000014"
        },
        {
            "transaction_token": "01JE9R4JX7J2J6EHJJWXJSYQ9X",
            "gateway_transaction_id": "84638439238",
            "ticket": "0048",
            "card_authorization_code": "749527",
            "paid_at": "2025-12-12T17:01:04.000Z",
            "status": "PARTIAL_REFUND",
            "amount": "40.500",
            "batch_number": "001",
            "establishment_number": "00000014"
        }
    ]
}
```

Cuerpo de la respuesta para un pago aprobado con Cuenta:

```
{
    "id": "ef81e7bc-fb68-4fd0-aade-6099c9747801",
    "qr": "example.qr",
    "status": "ACCEPTED",
    "deeplink": "https://www.preprod.modo.com.ar/pagar/",
    "created_at": "2026-08-18T17:20:22.871Z",
    "expiration_at": 600000,
    "expiration_date": "2026-08-18T17:30:22.871Z",
    "sub_payments": null,
    "custom_data": null,
    "transaction_data": {
        "created_at": "2026-08-18T17:21:08.045Z",
        "updated_at": "2026-08-18T17:21:08.045Z",
        "deleted_at": null,
        "id": "48a41afc-9f26-4b39-907e-137c2176f504",
        "payment_request_id": "ef81e7bc-fb68-4fd0-aade-6099c9747801",
        "transaction_token": "0c1b8f1f-47be-4e67-802c-a105209fe081",
        "reference_code": "NJD0XZ12",
        "gateway_transaction_id": null,
        "first_name": "Prueba",
        "last_name": "Macro",
        "dni": "23801244",
        "payment_method": "ACCOUNT",
        "payment_method_detail": {
            "type": "SAVINGS",
            "bank_name": "Macro",
            "last_digits": "6168"
        },
        "operation_code": "67REZ8NP1MOXLGK24KVGOP",
        "operation_error": null,
        "ticket": null,
        "card_authorization_code": null,
        "paid_at": "2026-08-18T17:21:07.829Z",
        "status": "APPROVED",
        "rewards": [],
        "installments": null,
        "sub_payments": null,
        "amount": "117.000",
        "payment_recipient": "33333333",
        "applied_smart_routing": "ALL",
        "tid": null,
        "batch_number": null,
        "establishment_number": null
    },
    "transactions": [
        {
            "transaction_token": "0c1b8f1f-47be-4e67-802c-a105209fe081",
            "reference_code": "NJD0XZ12",
            "first_name": "Prueba",
            "last_name": "Macro",
            "dni": "23801244",
            "payment_method": "ACCOUNT",
            "payment_method_detail": {
                "type": "SAVINGS",
                "bank_name": "Macro",
                "last_digits": "6168"
            },
            "operation_code": "67REZ8NP1MOXLGK24KVGOP",
            "paid_at": "2026-08-18T17:21:07.829Z",
            "status": "APPROVED",
            "rewards": [],
            "amount": "117.000",
            "payment_recipient": "33333333",
            "applied_smart_routing": "ALL"
        }
    ]
}

```

**Detalle**

- 

**id**: Es el ID de la payment request.
En el reporte de transacciones de Getnet es el **Cod. Transaccion Externo**.
- 

**qr**: QR generado en formato string.
- 

**status: **Estado final de la payment request. Opciones: ACCEPTED, REJECTED, REFUNDED, PARTIAL_REFUND.
Para pagos split para gateway Decidir no se informan los estados REFUNDED y PARTIAL_REFUND ya que las devoluciones se ejecutan directamente contra los servicios de Decidir.
- 

**deeplink**: Link generado para pagos mobile.
- 

**created_at**: Fecha creación de la payment-request.
- 

**expiration_date**: Fecha expiración de la payment-request.
- 

**sub_payments:** Arreglo donde se devuelve lo mismo que se especificó en la payment-request para cobros con split de pagos
- 

**transaction_data**: Proporciona información detallada sobre el pago.

  - 

**id:** transaction_data_id.
  - 

**payment_request_id: ** Es el ID de la payment request.
  - 

**transaction_token:** token de la transacción. Es un dato interno de MODO.
  - 

**reference_code:** número de referencia que ve el usuario en el detalle de la transacción de su app bancaria.
  - 

**gateway_transaction_id:** Es el ID devuelto por el procesador del pago (ID Payway).
Disponible únicamente para gateways Decidir, Decidir Plus e IPG. Para Decidir y Decidir Plus es el ID Payway.
  - 

**first_name:** Nombre de la persona que realiza el pago.
  - 

**last_name:** Apellido de la persona que realiza el pago.
  - 

**dni:** Documento nacional de identidad de la persona que realiza el pago.
  - 

**payment_method:** Medio de pago utilizado. Opciones: `CARD` (tarjeta) o `ACCOUNT` (cuenta bancaria).
  - 

**payment_method_detail:** Detalle del instrumento con el que se pagó. **Los campos que trae dependen del **`payment_method`, no es el mismo objeto para un pago con tarjeta que para uno con cuenta.

Cuando `payment_method` es `CARD`

    - 

**bin:** Primeros 6 dígitos de la tarjeta.
    - 

**type:** Tipo de tarjeta, puede ser CREDIT o DEBIT.
    - 

**bank_name:** Nombre del banco emisor.
    - 

**issuer_name:** Marca de la tarjeta. Opciones: american_express, cabal, maestro, master, naranja, visa, diners_club, confiable .
    - 

**last_digits:** Últimos 4 dígitos.

Cuando `payment_method` es `ACCOUNT` aplicable para pagos con PCT, con transferencia y con dinero en cuenta.

    - 

**type:** Tipo de cuenta. Opciones: `SAVINGS` (caja de ahorro) o `CURRENT` (cuenta corriente).
    - 

**bank_name:** Nombre del banco de la cuenta.
    - 

**last_digits:** Últimos 4 dígitos de la cuenta.

  - 

**operation_code:** 

    - 

con Fiserv es el `order.id`, que Fiserv llama UID y aparece en su archivo de rendición.
    - 

con Payway es el `intention_id`.

  - 

**operation_error:** Información sobre por qué falló el pago.
  - 

**original_error**: Información sobre por qué falló el pago. Mapeo interno de los errores devueltos por los gateways de pago.
  - 

**message**: Error original que devuelve el gateway de pago de por qué falló el pago.
**Este campo está próximo a deprecarse, por lo que recomendamos no utilizarlo.**
  - 

**original_error_code**: Error original que devuelve el gateway de pago de por qué falló el pago.
  - 

**ticket:** Número de ticket/cupón de la operación de la pasarela de pagos (gateway). Cuando la payment request es creada con split de pagos, se devuelve en null, y este dato viene dentro del arreglo sub_payments.
Disponible únicamente para gateways Decidir, Decidir Plus, IPG y Line.
  - 

**card_authorization_code:** Número de autorización correspondiente a una transacción de cobro. Cuando la payment request es creada con split de pagos, se devuelve en null, y este dato viene dentro del arreglo sub_payments.
  - 

**paid_at:** Fecha del pago.
  - 

**status:** Estado del pago. Opciones: ACCEPTED, REJECTED.
  - 

**rewards:** Listado de todas las promociones que tenía disponible el usuario al momento de pagar. No significa que al usuario le hayan aplicado todas.
  - 

**installments:** Datos sobre las cuotas en las que se realizó el pago.

    - 

**cft:** costo financiero total
    - 

**amount:** monto de cada cuota a pagar por el usuario (se tienen en cuenta los interéses de financiación)
    - 

**real_quantity**: Proporciona información sobre cómo se ha distribuido un pago en cuotas reales durante el procesamiento. Si el valor es 1, significa que el pago se procesó como un único cargo sin cuotas. Si el valor es mayor, indica que el pago se dividió en la cantidad especificada de cuotas reales.
    - 

**quantity**: Es el valor de cuota que se envía al aceptador en el campo installments para procesar correctamente los pagos con financiación, teniendo en cuenta que para los planes cuota MiPyME se envían los mismos códigos de cuota que se utilizan en las terminales.

******

******

| Plan Cuota MiPyME | Opción en terminal |
| --- | --- |
| 3 | 13 |
| 6 | 16 |

- 

  - 

**sub_payments**: Cuando la payment-request es creada con split de pagos, tendrá esta propiedad con los valores que indican los valores a cobrar por cada subpago/site_id

    - 

**tid:** transaction ID propio de las marcas.
Disponible para pagos aprobados para las marcas Visa, Master y AMEX para gateway Decidir.
    - 

**amount**: monto total por el que se transaccionó en determinado subpago teniendo en cuenta intereses de financiación en caso de corresponder.
    - 

**status**: Estado del sub_payment, cuando todos dan approved el pago será ACCEPTED.
    - 

**ticket**: Número de ticket/cupón de la operación de la pasarela de pagos (gateway).
    - 

**site_id**: Es el identificador brindado por el gateway de pago donde se cursó la transacción.
Disponible únicamente para gateway Decidir.
    - 

**installments**: Es el valor de cuota que se envía al aceptador en el campo installments para procesar correctamente los pagos con financiación, teniendo en cuenta que para los planes cuota MiPyME se envían los mismos códigos de cuota que se utilizan en las terminales.

******

******

| Plan Cuota MiPyME | Opción en terminal |
| --- | --- |
| 3 | 13 |
| 6 | 16 |

- 

  - 

    - 

**subpayment_id**: ID identificatorio sobre el subpago.
    - 

**card_authorization_code**: Número de autorización correspondiente a una transacción de cobro.

  - 

**amount**: monto pagado por el usuario teniendo en cuenta intereses de financiación en caso de corresponder.
  - 

**payment_recipient**: Es el identificador brindado por el gateway de pago donde se cursó la transacción.
Para gateway Line siempre se devuelve “line-default”, y para gateway Getnet “getnet-default”.
  - 

**applied_smart_routing**: Especifica si al pago aplicó smart routing y la configuración que tenía el mismo. Existen 3 posibles valores:

    - 

**rewards:** el pago aplicó para SR, y este estaba configurado para que únicamente aplique para pagos con promoción de financiación.
    - 

**all:** el pago aplicó para SR, y este estaba configurado para que aplique para todos los pagos.
    - 

**null:** el pago no aplicó para SR.

  - 

**tid:** transaction ID propio de las marcas.
Disponible para pagos aprobados para las marcas Visa, Master y AMEX para gateways Decidir, Decidir Plus y Getnet.
Cuando la payment request es creada con split de pagos, se devuelve en null, y este dato viene dentro del arreglo sub_payments.
  - 

**batch_number:** número de lote de la operación de la pasarela de pagos (gateway).
Disponible únicamente para gateway IPG.
  - 

**establishment_number:** número de comercio de la operación de la pasarela de pagos (gateway).
Disponible únicamente para gateway IPG.

- 

**transactions**: Proporciona la misma información detallada sobre el pago que el objeto **transaction_data**, con el agregado de:

  - 

Se añade el historial de las devoluciones que se hayan efectuado para todos los pagos excepto aquellos pagos split para gateway Decidir.
  - 

**operation_error:** Información sobre por qué falló el pago.

    - 

**original_error**: Información sobre por qué falló el pago. Mapeo interno de los errores devueltos por los gateways de pago.
    - 

**message**: Error original que devuelve el gateway de pago de por qué falló el pago.
**Este campo está próximo a deprecarse, por lo que recomendamos no utilizarlo.**
    - 

**original_error_code**: Error original que devuelve el gateway de pago de por qué falló el pago.

**Asimetría de nombres GET vs Webhook**

Los datos de la cuenta bancaria se exponen con distinto naming según el contrato:

****

****

****

****

| Dato | Get Payment Data | Webhook | Valores posibles |
| --- | --- | --- | --- |
| Medio de pago | payment_method | payment_method | CARD / ACCOUNT |
| Contenedor del detalle | payment_method_detail | Tarjeta: cardCuenta: account | Objeto |
| Tipo | payment_method_detail.type | Tarjeta: card.card_type Cuenta: account.account_type | Tarjeta: CREDIT / DEBITCuenta: SAVINGS / CURRENT |
| Banco | payment_method_detail.bank_name | Tarjeta: card.bank_name Cuenta: account.bank_name | String (ej. "Macro", "BBVA") |
| Últimos dígitos | payment_method_detail.last_digits | Tarjeta: card.last_digitsCuenta: account.last_digits | String (ej. "6168") |
| BIN (solo tarjeta) | payment_method_detail.bin | card.bin | String (ej. "490698") |
| Marca (solo tarjeta) | payment_method_detail.issuer_name | card.issuer_name | visa, master, american_express, cabal, maestro, naranja, diners_club, confiable |
| Código de operación (solo cuenta) | operation_code | operation_code | String — ID de Coelsa. Utilizado para la conciliación de transferencias |

**Posibles operation_error.original_error**

****

****

| Operation_error | Detalle |
| --- | --- |
| TRANSACTION_ERROR | El usuario eligió pagar con una determinada cantidad de cuotas proveniente de una promoción que no fue correctamente vinculada al storeId con el que se generó la intención de pago. |
| SECURITY_CODE_ERROR | El código de seguridad que ingreso de su tarjeta es incorrecto. Por favor vuelva a ingresarlo en "billetera" o elimine la tarjeta y vuelva a cargarla de manera correcta. |
| INVALID_MERCHANT | Este error indica que los detalles ingresados son incorrectos o que su establecimiento comercial no funciona. |
| DENIED_RETAIN_CARD | El banco emisor rechaza la transacción ya que se sospecha que existe un fraude en este número de tarjeta de crédito. El pago ha sido rechazado. Reintente con otro medio de pago.Supervise las transacciones posteriores para verificar si hay transacciones fraudulentas en tarjetas alternativas. Si hay varias transacciones fraudulentas, comuníquese con nosotros. |
| DENIED | El pago ha sido rechazado. Reintente con otro medio de pago. Este tipo de rechazos frecuentemente, sobre todo los de código de error “05”, suceden porque la operación no pasa alguna de las reglas del motor de riesgo. |
| DENIED_05 | El pago ha sido rechazado. Reintente con otro medio de pago. Este tipo de rechazos frecuentemente, sobre todo los de código de error “05”, suceden porque la operación no pasa alguna de las reglas del motor de riesgo. |
| DENIED_SYSTEM_ERROR | El pago fue denegado por el sistema. Generalmente, está asociado a que el comercio no acepta un medio de pago que debería aceptar. |
| INVALID_AMOUNT | No fue posible procesar su pago en este momento. Intente nuevamente más tarde. |
| INVALID_CARD | Alguno de los datos ingresados no es correcto. Revíselos e intente nuevamente, o pruebe con otro medio de pago. |
| DENIED_OFFLINE_ISSUER | Hubo un problema al comunicarse con el banco emisor para autorizar la transacción. El cliente debe intentar procesar esta transacción nuevamente. Si el problema persiste, el titular de la tarjeta debe comunicarse con su banco. o intente con otro medio de pago. |
| DENIED_UNAVAILABLE_INSTALLMENTS | No opera en cuotas. La cantidad de cuotas seleccionada es inválida. Intente nuevamente en una sola cuota. |
| NOT_CURRENT_CARD | Su tarjeta aún no se encuentra vigente. Reintente con otro medio de pago. |
| MAX_INSTALLMENTS_EXCEEDED | La cantidad de cuotas seleccionada es inválida. Intente nuevamente con otro plan de cuotas. |
| INVALID_CARD_EXPIRATION_DATE | Detectamos un error en la fecha de vencimiento que ingresó en su tarjeta, por favor borrar la tarjeta y vuelva a ingresarla correctamente. |
| LIMIT_EXCEEDED | Ha excedido el límite de su tarjeta. Intente con otro medio de pago. |
| INSUFFICIENT_FUNDS | No fue posible procesar su pago por fondos insuficientes en este momento. Intente nuevamente más tarde. |
| EXPIRED_CARD | La tarjeta de crédito que está utilizando está vencida. Reintente con otro medio de pago. |
| DISABLED_CARD | La tarjeta de crédito que está utilizando no está habilitada. Llame para habilitarla e intente nuevamente, o utilice otro medio de pago. |
| PENDING_AUTHORIZATION | Esta operación requiere autorización. Llame al número que figura en el dorso de su tarjeta para autorizar el pago, e intente nuevamente. |
| DENIED_INVALID_INSTALLMENTS | La cantidad de cuotas seleccionada es inválida. Intente nuevamente con otro plan de cuotas. |
| DENIED_OFFLINE_ISSUER | Hubo un problema al comunicarse con el banco emisor para autorizar la transacción. El cliente debe intentar procesar esta transacción nuevamente. Si el problema persiste, el titular de la tarjeta debe comunicarse con su banco o intentar otro medio de pago. |
| INVALID_CARD_TRANSACTION_NOT_ALLOWED | Transacción no permitida para esta tarjeta. |
| RISKY | Se considera el pago riesgoso por el motor de riesgo de MODO. |
| EXTERNAL_RISK | Se considera el pago riesgoso por un motor de riesgo externo. |
| PIN_ERROR | Error con el número de pin de la tarjeta |
| INVALID_CARD_DECLINED | Tarjeta invalida - rechazada |
| INVALID_CARD_INCORRECT_MANUAL_ENTRY | Tarjeta invalida - entrada manual incorrecta. |
| INVALID_CARD_INVALID_SERVICE | Tarjeta invalida - servicio inválido. |
| INVALID_CARD_INVALID_NUMBER | Numero de tarjeta invalido |
| INVALID_AUTHENTICATION_CREDENTIALS | Credenciales de autenticación inválidas |
| REQUEST_AUTHORIZATION_CARD | Error en el pedido de autorización de la tarjeta. |
| INVALID_PARAM_PAYMENT_METHOD_ID | Parámetro método de pago inválido. |

 **Posibles bank_names**

| Banco del Sol |
| --- |
| REBA |
| Credicoop |
| Comafi |
| NaranjaX |
| Banco Saenz |
| Brubank |
| Banco Columbia |
| Credito Regional |
| Banco Coinag |
| Banco Municipal |
| CMF |
| Banco Mariva |
| Banco Roela |
| Banco Nación |
| Macro |
| Banco San Juan |
| Banco Santa Cruz |
| Patagonia |
| Hipotecario |
| BPN |
| Banco Piano |
| ICBC |
| Galicia |
| Banco Santa Fe |
| Banco Entre Rios |
| BANCOR |
| Santander |
| Banco Meridian |
| BBVA |
| Banco Dino |
| YOY |
| Ciudad |
| Banco Bica |
| Supervielle |
| Banco Corrientes |
| Galicia Más |

**Respuestas de Error:**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#respuestas-de-error)

- 

**400** **Bad Request**: Si faltan parámetros obligatorios o los parámetros son inválidos.
- 

**401** **Unauthorized**: Si las credenciales proporcionadas son incorrectas.
- 

**500** **Internal Server Error**: Si hay un error interno en el servidor.

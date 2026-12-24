# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Estados / Rejected

- URL: https://merchants.modo.com.ar/docs/5a9a2cd3-fc97-41f1-aee6-28897e688b09
- Título: Rejected
- Actualizado: 2026-12-17T17:30:16.612Z

El estado **Rejected** indica que la transacción de pago ha sido rechazada. Este estado ocurre cuando se encuentran problemas durante el procesamiento o la autorización de la transacción, y la entidad financiera o el sistema de pago correspondiente ha denegado la operación.

**Ejemplo de implementación REJECTED con Tarjeta**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/webhook/rejected#ejemplo-de-implementaci%C3%B3n)

```
{
    "id": "afc38984-8b93-4fc2-b83f-361fa6579d8f",
    "status": "REJECTED",
    "external_intention_id": "91f6e93d-3635-4b6b-abf7-ede0691deb0d",
    "message": "2024-02-29T20:27:45.323Z",
    "gateway_site_transaction_id": "91f6e93d-3635-4b6b-abf7-ede0691deb0d",
    "gateway_transaction_id": "657137160",
    "amount": 5.00,
    "payment_recipient": "92002480",
    "establishment_number": "00000014",
    "payer": {
        "first_name": "Jose",
        "last_name": "Martinez",
        "dni": "33445566"
    },
    "payment_method":"CARD",
    "card": {
        "bank_name": "BBVA",
        "issuer_name": "visa",
        "bin": "490698",
        "last_digits": "1228",
        "card_type": "CREDIT"
    },
    "installments": {
        "quantity": 1,
        "real_quantity": 1,
        "amount": 5.00
    },
    "ticket": "305",
    "operation_error": "INVALID_MERCHANT",
    "original_error_code": "3 | invalid_card: COMERCIO INVALIDO",
    "signature": {
        "payload": "...",
        "protected": "...",
        "signature": "..."
    }
}
```

**Ejemplo de implementación REJECTED con Cuenta**

```
{
    "id": "13acbad4-cad4-436e-b595-619e1f38cfaa",
    "status": "REJECTED",
    "external_intention_id": "e0cc6cf1-ffa2-43e0-a0e6-dec121c9943e",
    "message": "example.message",
    "amount": 91,
    "payment_recipient": "33333333",
    "payer": {
        "first_name": "Prueba",
        "last_name": "Macro",
        "dni": "23801244"
    },
    "payment_method": "ACCOUNT",
    "account": {
        "bank_name": "Macro",
        "last_digits": "6168",
        "account_type": "SAVINGS"
    },
    "operation_code": "67REZ8NP1MOXLGK24KVGOP",
    "installments": {},
    "operation_error": "TRANSACTION_ERROR",
    "original_error_code": "error que retorna el adquirente",
    "signature": {
        "payload": "example.payload",
        "protected": "example.protected",
        "signature": "example.signature"
    }
}

```

**Detalle**

- 

**id**: Es el ID de la payment request.
En el reporte de transacciones de Getnet es el **Cod. Transaccion Externo**.
- 

**status**: Es el estado actual de la payment request, en este caso indicando el escaneo del mismo.
- 

**external_intention_id**: Es el ID que se envía al crear la payment request con la propiedad **external_intention_id**.
- 

**message**: Este puede ser cualquier mensaje de tipo string que envíe el e-commerce al momento de crear la payment request.
- 

**gateway_site_transaction_id:** Se devuelve el mismo valor que el campo external_intention_id.
Disponible únicamente para gateways Decidir, Decidir Plus e IPG. Para Decidir y Decidir Plus es el ID de operación.
- 

**gateway_transaction_id**: Es el ID devuelto por el procesador del pago (ID Payway).
Disponible únicamente para gateways Decidir, Decidir Plus e IPG. Para Decidir y Decidir Plus es el ID Payway.
- 

**amount**: monto total pagado por el usuario teniendo en cuenta intereses de financiación en caso de corresponder.
- 

**payment_recipient**: Es el identificador brindado por el gateway de pago donde se cursó la transacción.
Para gateway Line siempre se devuelve “line-default”, y para gateway Getnet “getnet-default”.
- 

**establishment_number:** número de comercio de la operación de la pasarela de pagos (gateway).
Disponible únicamente para gateway IPG.
- 

**batch_number**: Número de lote de la operación de la pasarela de pagos
- 

**payer**: Datos del pagador.

  - 

**first_name**: Nombre de la persona que realiza el pago.
  - 

**last_name**: Apellido de la persona que realiza el pago.
  - 

**dni**: Documento nacional de identidad de la persona que realiza el pago.

- 

**payment_method: **Medio de pago utilizado. Opciones: `CARD` (tarjeta) o `ACCOUNT` (cuenta bancaria).
- 

**card**: Proporciona información detallada sobre la tarjeta utilizada para realizar el pago. Llega en los pagos con* *`payment_method: CARD`. Aquí están los campos incluidos.

  - 

**bank_name**: Nombre del banco emisor.
  - 

**issuer_name**: Marca de la tarjeta. Opciones: american_express, cabal, maestro, master, naranja, visa, diners_club, confiable .
  - 

**bin**: Primeros 6 dígitos de la tarjeta
  - 

**last_digit**: Últimos 4 dígitos.
  - 

**card_type**: Tipo de tarjeta, puede ser CREDIT o DEBIT.

- 

**account: **Datos de la cuenta con la que se intentó pagar. Llega en los pagos con `payment_method: ACCOUNT`, en lugar del objeto `card`.

  - 

**bank_name**: Nombre del banco de la cuenta.
  - 

**last_digits**: Últimos 4 dígitos de la cuenta.
  - 

**account_type**: Tipo de cuenta. Opciones: `SAVINGS` (caja de ahorro) o `CURRENT` (cuenta corriente).

- 

**operation_code**: 

  - 

con Fiserv es el `order.id`, que Fiserv llama UID y aparece en su archivo de rendición.
  - 

con Payway es el `intention_id`.

- 

**installments**: Datos sobre las cuotas en las que se realizó el pago.

  - 

**amount:** monto de cada cuota a pagar por el usuario (se tienen en cuenta los interéses de financiación)
  - 

**cft:** costo financiero total
  - 

**realQuantity**: Proporciona información sobre cómo se ha distribuido un pago en cuotas reales durante el procesamiento. Si el valor es 1, significa que el pago se procesó como un único cargo sin cuotas. Si el valor es mayor, indica que el pago se dividió en la cantidad especificada de cuotas reales.
  - 

**quantity**: Es el valor de cuota que se envía al aceptador en el campo installments para procesar correctamente los pagos con financiación, teniendo en cuenta que para los planes cuota MiPyME se envían los mismos códigos de cuota que se utilizan en las terminales.

******

******

| Plan Cuota MiPyME | Opción en terminal |
| --- | --- |
| 3 | 13 |
| 6 | 16 |

- 

**ticket**: Número de ticket/cupón de la operación de la pasarela de pagos (gateway). Cuando la payment request es creada con split de pagos, se devuelve en null, y este dato viene dentro del arreglo sub_payments.
Disponible únicamente para gateways Decidir, Decidir Plus, IPG y Line.
- 

**operation_error**: Información sobre por qué falló el pago. Mapeo interno de los errores devueltos por los gateways de pago.
- 

**original_error_code**: Error original que devuelve el gateway de pago de por qué falló el pago.
- 

**sub_payments**: Cuando la payment-request es creada con split de pagos, tendrá esta propiedad con los valores que indican los valores a cobrar por cada subpago/site_id. 

  - 

 **amount**: monto total por el que se transaccionó en determinado subpago teniendo en cuenta intereses de financiación en caso de corresponder.
  - 

**card_authorization_code**: Número de autorización correspondiente a una transacción de cobro.
  - 

**batch_number**: Número de lote de la operación de la pasarela de pagos.
  - 

**installments**: Es el valor de cuota que se envía al aceptador en el campo installments para procesar correctamente los pagos con financiación, teniendo en cuenta que para los planes cuota MiPyME se envían los mismos códigos de cuota que se utilizan en las terminales.
  - 

**site_id**: Es el identificador brindado por el gateway de pago donde se cursó la transacción. Disponible únicamente para gateway Decidir.
  - 

**status**: Estado del sub_payment.
  - 

**subpayment_id**: ID identificatorio sobre el subpago.
  - 

**ticket**: Número de ticket/cupón de la operación de la pasarela de pagos (gateway).
  - 

**tid**: Transaction ID propio de las marcas. Disponible para pagos aprobados para las marcas Visa, Master y AMEX para gateway Decidir.

- 

**signature**: Objeto que permite verificar la firma del payload y confirmar que fue enviado por MODO.

**Posibles operaton_errors**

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

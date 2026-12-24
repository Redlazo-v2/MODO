# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Estados / Accepted

- URL: https://merchants.modo.com.ar/docs/1dd1e5fc-b923-481e-b1d9-7d82f8ba4b00
- Título: Accepted
- Actualizado: 2026-12-17T17:30:26.580Z

El estado **Accepted** indica que la transacción de pago ha sido aceptada y procesada con éxito. Los fondos han sido transferidos correctamente, y la transacción ha llegado a su conclusión de manera satisfactoria.

**Ejemplo de implementación ACCEPTED con Tarjeta**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/webhook/accepted#ejemplo-de-implementaci%C3%B3n)

```
{
  "id": "f15c5daf-a91e-4ec2-a2fd-86d656c82f4c",
  "status": "ACCEPTED",
  "external_intention_id": "7e321949-e339-4800-ae00-bd0e2db86b47",
  "message": "example.message",
  "gateway_site_transaction_id": "7e321949-e339-4800-ae00-bd0e2db86b47",
  "gateway_transaction_id": "14593300",
  "amount": 50,
  "card_authorization_code": "113252",
  "payment_recipient": "92002480",
  "tid": "385272674904516",
  "batch_number": "001",
  "establishment_number": "00000014",
  "payer": {
    "first_name": "Jose",
    "last_name": "Martinez",
    "dni": "33445566"
  },
  "payment_method": "CARD",
  "card": {
    "bank_name": "BBVA",
    "issuer_name": "visa",
    "bin": "490698",
    "last_digits": "1228",
    "card_type": "CREDIT"
  },
  "installments": {
    "quantity": 16,
    "real_quantity": 6,
    "amount": 8.33,
    "cft": 0
  },
  "ticket": "9",
  "signature": {
    "payload": "example.payload",
    "protected": "example.protected",
    "signature": "example.signature"
  }
}
```

**Ejemplo de implementación ACCEPTED con Cuenta**

```
{
  "id": "ef81e7bc-fb68-4fd0-aade-6099c9747801",
  "status": "ACCEPTED",
  "external_intention_id": "1af0a9d1-d171-4b2f-984d-bec149a15447",
  "message": "example.message",
  "amount": 117,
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
  "subpayments": [],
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
En el reporte de transacciones de Getnet es el **Cod. de Transaccion**.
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

**card_authorization_code:** Número de autorización correspondiente a una transacción de cobro.
Cuando la payment request es creada con split de pagos, se devuelve en null, y este dato viene dentro del arreglo sub_payments.
- 

**payment_recipient**: Es el identificador brindado por el gateway de pago donde se cursó la transacción.
Para gateway Line siempre se devuelve “line-default”, y para gateway Getnet “getnet-default”.
Para pagos con Cuenta es el Id del adquirente.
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

**payer**: Datos del pagador.

  - 

**first_name**: Nombre de la persona que realiza el pago.
  - 

**last_name**: Apellido de la persona que realiza el pago.
  - 

**dni**: Documento nacional de identidad de la persona que realiza el pago.

- 

**payment_method**: Medio de pago utilizado. Opciones: CARD (tarjeta) o ACCOUNT (cuenta bancaria).
- 

**card**: Proporciona información detallada sobre la tarjeta utilizada para realizar el pago. Llega en los pagos con* *`payment_method: CARD`*.* Aquí están los campos incluidos.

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

**account**: Datos de la cuenta con la que se pagó. Llega en los pagos con `payment_method: ACCOUNT`, en lugar del objeto `card`. Este objeto viene cuando se realiza un pago con PCT, con transferencia o con dinero en cuenta.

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

**signature**: Objeto que permite verificar la firma del payload y confirmar que fue enviado por MODO.
- 

**sub_payments**: Cuando la payment-request es creada con split de pagos, tendrá esta propiedad con los valores que indican los valores a cobrar por cada subpago/site_id

  - 

**amount**: monto total por el que se transaccionó en determinado subpago teniendo en cuenta intereses de financiación en caso de corresponder.
  - 

**card_authorization_code**: Número de autorización correspondiente a una transacción de cobro.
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

**site_id**: Es el identificador brindado por el gateway de pago donde se cursó la transacción.
Disponible únicamente para gateway Decidir.
  - 

**status**: Estado del sub_payment, cuando todos dan approved el pago será accepted.
  - 

**subpayment_id**: ID identificatorio sobre el subpago.
  - 

**ticket**: Número de ticket/cupón de la operación de la pasarela de pagos (gateway).
  - 

**tid:** transaction ID propio de las marcas.
Disponible para pagos aprobados para las marcas Visa, Master y AMEX para gateway Decidir.
  - 

**batch_number**: Número de lote de la operación de la pasarela de pagos.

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

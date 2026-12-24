# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Split de pagos

- URL: https://merchants.modo.com.ar/docs/cbbac79b-68a5-43ac-9e8a-4b15dad314f1
- Título: Split de pagos
- Actualizado: 2025-09-29T21:53:23.367Z

También ofrecemos la posibilidad de realizar operaciones con un split de pago, lo que permite distribuir el pago entre múltiples destinatarios. Para utilizar esta funcionalidad, es necesario incluir la información correspondiente en la solicitud, especificando los sub pagos.

⚠️ **Nota:** es importante tener en cuenta que el split de pago está disponible únicamente para:

- 

DECIDIR 2.0 / Tradicional, y donde se requiere una configuración en el gateway de pagos llamada pagos distribuidos.
- 

Line Payments

**Autenticación**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#autenticaci%C3%B3n)

Para acceder a esta API, se requiere autenticación mediante un token de acceso.

**Crear Payment Request**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#crear-intenci%C3%B3n-de-pago)

**Endpoint**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#endpoint)

POST {{base_url}}/v2/payment-requests/

**Parámetros de la solicitud**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#par%C3%A1metros-de-la-solicitud)

****

****

****

****

[](https://merchants.modo.com.ar/docs/f786d7df-655a-464a-be85-411a806b055a)

[](https://www.iso.org/iso-8601-date-and-time-format.html)

| Parámetro | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| description | string | ✅ | Descripción de la operación |
| amount | float | ✅ | Monto de la operación.Un máximo de 13 caracteres, y de 2 decimales en caso de corresponder. |
| currency | string | ✅ | La moneda utilizada para el precio del producto. En este caso, se utiliza el código 'ARS' que representa el peso Argentino (es el único permitido) |
| cc_code | string | ✅ | Identificador que utilizamos para mostrar la financiación disponible a los usuarios al momento de pagar.Listado de condiciones comerciales genéricas |
| processor_code | string | ✅ | Identificador que contiene la configuración del gateway de pago que permite que se procese la transacción de forma correcta |
| external_intention_id | string | ✅ | ID que identifica a la operación. Es transversal a modo y al gateway.Debe ser un campo unívoco, lo que implica que debe de cambiar por cada Payment Request.Similar al número de pedido u orden dentro de una tienda online. Si usan este mejor aún. |
| expiration_date | string | ❌ | La fecha y hora de vencimiento son opcional para la creación de la intención de cobro. En formato ISO 8601 (formato básico YYYY-MM-DDTHH:MM:SS). En caso de que no se envíe el campo, el valor por defecto es 10 minutos. |
| message | string | ❌ | Proporciona un medio para que el comerciante incluya un mensaje relevante que necesita ser transmitido junto con la payment request, hasta que se reciba en el webhook correspondiente. Este mensaje se lleva a través de todos los estados del pago. |
| webhook_notification | string | ❌ | URL a la que se envía la notificación vía webhook. De no indicarse, se utiliza el valor por defecto configurado en la tienda cuando se dió de alta. |
| customer | object | ❌ | Objeto con información del cliente que está realizando la compra en la tienda online. |
| shipping_address | object | ❌ | Objeto con información del domicilio de envío de la compra.No aplica para productos/servicios digitales. |
| items | array | ❌ | Arreglo con información del carrito de compra del cliente. |
| sub_payments | array | ✅ | Arreglo de subpagos, cada uno indicando la información del destinatario y el monto que le corresponde.Es opcional en el endpoint, pero si se quiere realizar un split de pago es obligatorio. |

**Customer**

****

****

****

****

[](https://www.iso.org/iso-8601-date-and-time-format.html)

| Atributo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| full_name | string | ✅ | Nombre y apellido |
| email | string | ✅ | Mail |
| identification | string | ✅ | DNI/CUIL/CUIT |
| birth_date | string | ✅ | Fecha de nacimiento.En formato ISO 8601 (formato básico YYYY-MM-DD) |
| phone | string | ✅ | Número de celular |
| id | string | ✅ | Identificador del cliente en la tienda.Debe ser único e irrepetible |
| invoice_address | object | ✅ | Arreglo con información del domicilio de facturación del cliente. |

**Invoice y Shipping Adress**

****

****

****

****

| Atributo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| state | string | ✅ | Provincia |
| city | string | ✅ | Ciudad |
| zip_code | string | ✅ | Código postal |
| street | string | ✅ | Calle |
| number | string | ✅ | Altura |

**Items**

****

****

****

****

| Atributo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| description | string | ✅ | Descripción del ítem/producto |
| quantity | integer | ✅ | Cantidad del producto |
| unit_price | inte | ✅ | Precio unitario del producto |
| image | string | ✅ | Imágen del producto.Debe soportar HTTPS |
| sku | string | ✅ | Identificador del producto en la Tienda. Debe ser único e irrepetible |
| category_name | string | ✅ | Categoría del producto |

**Sub Payments**

****

****

****

****

****

| Atributo | Tipo | Requerido | Gateway | Descripción |
| --- | --- | --- | --- | --- |
| payment_recipient | string | ❌ | Decidir 2.0 | El identificador único de la tienda externa que recibirá el subpago.En Decidir es el Site Id, pudiéndose especificar tanto el siteId hijo como el padre.Para Decidir es un campo obligatorio, no así para Line. |
| amount | float | ✅ | Decidir 2.0Line | El monto del subpago en la moneda ya especificada.Un máximo de 13 caracteres, y de 2 decimales en caso de corresponder. |
| seller | string | ❌ | Nombre del seller que recibe el subpago.No es el soft descriptor. |  |
| description | string | ❌ | Descripción del subpago |  |
| establishment_numbers | array | ❌ | Line | Números de establecimiento para el subpago.Para Line es un campo obligatorio, no así para Decidir. |

**Establishment Numbers (únicamente para gateway Line)**

****

****

****

****

| Atributo | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| establishment_number | string | ✅ | Número de establecimiento |
| card_issuer | string | ✅ | Marca de la tarjeta. Posibles valores:VISA, MASTER, NARANJA, AMERICAN_EXPRESS, MAESTRO, CABAL, DINERS_CLUB, CONFIABLESiempre enviar el valor en mayúscula. |
| card_type | string | ❌ | Tipo de tarjeta. Posibles valores:CREDIT, DEBITSiempre enviar el valor en mayúscula.De no indicarse, admite ambos tipos. |

⚠️ **Importante**: la suma de todos los montos especificados en los subpagos debe ser igual al monto total definido en la payment request. Si la suma de los montos no coincide con el monto total, se producirá un error.

Tener en cuenta para el gateway Line que si para un subpago se especifica un número de establecimiento para determinada marca y/o tipo de tarjeta, también se debe especificar un número de establecimiento para la misma marca  y/o tipo de tarjeta en los demás subpagos. Sino se producirá un error.

Restricciones campo **expiration_date**:

- 

El tiempo mínimo de vencimiento es de 5 minutos a partir del momento en que se crea la Payment Request. Cualquier valor inferior a este tiempo resultará en un fallo en la creación de la Payment Request.
- 

El tiempo máximo de vencimiento es de 10 minutos a partir del momento en que se crea la Payment Request. Cualquier valor superior a este tiempo resultará en un fallo  en la creación de la Payment Request.
- 

Si no se proporciona ningún valor para este campo, se establecerá un tiempo de vencimiento predeterminado de 10 minutos.
- 

Si el tiempo de vencimiento especificado se supera, el usuario no podrá completar el pago asociado a la Payment Request.

**Ejemplo de cuerpo de solicitud**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#ejemplo-de-cuerpo-de-solicitud)** con Split de Pago para gateway Decidir 2.0**

```
{
    "description": "Descripción de la operación",
    "amount": 400.00,
    "currency": "ARS",
    "cc_code": "3CSI-6CSI-9CSI-12CSI",
    "processor_code": "P1000",
    "external_intention_id": "123456789",
    "webhook_notification": "https://www.myecommerce.com/notifications/",
    "message": "Este mensaje se traslada desde la intención de pago hasta el webhook",
    "sub_payments": [
        {
            "payment_recipient": "33333333",
            "amount": 100,
            "seller": "All Access",
            "description": "Costo de servicio"           
        },
        {
            "payment_recipient": "33333334",
            "amount": 300,
            "seller": "DF Entertainment",
            "description": "Valor del ticket"            
        }
    ]
    "customer": {
        "full_name": "Nombre y Apellido",
        "email": "mail@modo.com.ar",
        "identification": "DNI",
        "birth_date": "YYYY-MM-DD",
        "phone": "+541122334455",
        "id": "1234",
        "invoice_address": {
            "state": "Provincia",
            "city": "Ciudad",
            "zip_code": "Código postal",
            "street": "Calle",
            "number": "Altura"
        },
        "shipping_address": {
            "state": "Provincia",
            "city": "Ciudad",
            "zip_code": "Código postal",
            "street": "Calle",
            "number": "Altura"
        },
        "items": [
            {
                "description": "Descripción del ítem/producto",
                "quantity": 1,
                "image": "https://www.myecommerce.com/image.jpg",
                "category_name": "Categoría del producto",
                "sku": "123456"
            }
        ]
    }
```

**Ejemplo de cuerpo de solicitud**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#ejemplo-de-cuerpo-de-solicitud)** con Split de Pago para gateway Line.**

```
{
    "description": "Descripción de la operación",
    "amount": 400.00,
    "currency": "ARS",
    "cc_code": "3CSI-6CSI-9CSI-12CSI",
    "processor_code": "P1000",
    "external_intention_id": "123456789",
    "webhook_notification": "https://www.myecommerce.com/notifications/",
    "message": "Este mensaje se traslada desde la intención de pago hasta el webhook",
    "sub_payments": [
        {
            "amount": 100,
            "seller": "All Access",
            "description": "Costo de servicio" 
            "establishment_numbers": [
                {
                    "establishment_number": "24719411",
                    "card_issuer": "VISA",
                    "card_type": "CREDIT"
                },
                {
                    "establishment_number": "24719411",
                    "card_issuer": "MASTER",
                    "card_type": "CREDIT"
                }                
            ]
        },
        {
            "amount": 300,
            "seller": "DF Entertainment",
            "description": "Valor del ticket" 
            "establishment_numbers": [
                {
                    "establishment_number": "24719412",
                    "card_issuer": "VISA",
                    "card_type": "CREDIT"
                },
                {
                    "establishment_number": "24719412",
                    "card_issuer": "MASTER",
                    "card_type": "CREDIT"
                }                
            ]
        }
    ], 
    "customer": {
        "full_name": "Nombre y Apellido",
        "email": "mail@modo.com.ar",
        "identification": "DNI",
        "birth_date": "YYYY-MM-DD",
        "phone": "+541122334455",
        "id": "1234",
        "invoice_address": {
            "state": "Provincia",
            "city": "Ciudad",
            "zip_code": "Código postal",
            "street": "Calle",
            "number": "Altura"
        },
        "shipping_address": {
            "state": "Provincia",
            "city": "Ciudad",
            "zip_code": "Código postal",
            "street": "Calle",
            "number": "Altura"
        },
        "items": [
            {
                "description": "Descripción del ítem/producto",
                "quantity": 1,
                "image": "https://www.myecommerce.com/image.jpg",
                "category_name": "Categoría del producto",
                "sku": "123456"
            }
        ]
    }
```

**Respuesta Exitosa**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/creacion-intencion-pago#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

Para gateway Decidir

```
{
    "id": "2fecc0f6-19cd-4ff6-9a84-2532729b74ba",
    "qr": "example.qr",
    "deeplink": "https://www.preprod.modo.com.ar/pagar/",
    "created_at": "2025-04-25T08:07:15.964Z",
    "expiration_at": 600000,
    "expiration_date": "2025-04-25T08:17:15.965Z",
    "sub_payments": [
        {
            "payment_recipient": "33333333",
            "amount": 100,
            "seller": "All Access",
            "description": "Costo de servicio" 
        },
        {
            "payment_recipient": "33333334",
            "amount": 300,
            "seller": "DF Entertainment",
            "description": "Valor del ticket" 
        }
    ],
    "best_installment": {
        "quantity": null,
        "has_interest": null
    }
}
```

Para gateway Line

```
{
    "id": "cb5cf92c-d2b5-4dc8-8ae2-f5c4e9ed8151",
    "qr": "example.qr",
    "deeplink": "https://www.preprod.modo.com.ar/pagar/",
    "created_at": "2025-04-25T08:04:57.801Z",
    "expiration_at": 600000,
    "expiration_date": "2025-04-25T08:14:57.801Z",
    "sub_payments": [
        {
            "amount": 100,
            "seller": "All Access",
            "description": "Costo de servicio" 
            "establishment_numbers": [
                {
                    "establishment_number": "24719411",
                    "card_issuer": "VISA",
                    "card_type": "CREDIT"
                },
                {
                    "establishment_number": "24719411",
                    "card_issuer": "MASTER",
                    "card_type": "CREDIT"
                }                
            ]
        },
        {
            "amount": 300,
            "seller": "DF Entertainment",
            "description": "Valor del ticket" 
            "establishment_numbers": [
                {
                    "establishment_number": "24719412",
                    "card_issuer": "VISA",
                    "card_type": "CREDIT"
                },
                {
                    "establishment_number": "24719412",
                    "card_issuer": "MASTER",
                    "card_type": "CREDIT"
                }                
            ]
        }
    ],
    "best_installment": {
        "quantity": null,
        "has_interest": null
    }
}
```

**Respuestas de Error:**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#respuestas-de-error)

- 

**400** **Bad Request**: Si faltan parámetros obligatorios o los parámetros son inválidos.
- 

**401** **Unauthorized**: Si las credenciales proporcionadas son incorrectas.
- 

**500** **Internal Server Error**: Si hay un error interno en el servidor.

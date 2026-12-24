# Botón de Pago (sdk) / Nuevo SDK v2 / Listado de condiciones comerciales genéricas

- URL: https://merchants.modo.com.ar/docs/f786d7df-655a-464a-be85-411a806b055a
- Título: Listado de condiciones comerciales genéricas
- Actualizado: 2025-07-15T12:49:30.414Z

Cuando solicitaste tus credenciales de MODO, te compartimos un **processor_code **que es es el identificador que contiene la configuración del gateway de pago que permite que se procese la transacción de forma correcta.

Ahora bien, también vas a necesitar conocer el **cc_code** que es el identificador que contiene la configuración de cuotas que el usuario va a ver dentro del flujo de pago al momento de escanear el QR.

Para este último, tenemos disponible un listado de condiciones comerciales genéricas, para que vos elijas el que precises, y en caso de querer modificar la financiación disponible para tus clientes, lo puedas hacer de forma independiente.

El **cc_code** está formado por el código de cuota del adquirente + CSI/CCI según corresponda

- 

CSI: cuotas sin interés (el costo financiero lo absorve el comercio/banco)
- 

CCI: cuotas con interés (lo absorve el usuario)

Desde MODO utilizamos los códigos de cuotas que utilizan Payway y Fiserv para cuotas tradicionales como planes especiales. En el caso de planes especiales, únicamente disponemos del plan Cuota MiPyME que es exclusivo para los gateways Decidir y Decidir+ de Payway.

De este modo, el código se va a formar por el código de cuota del adquirente + CSI/CCI según corresponda

- 

el código para 3 cuotas MiPyME sin interés quedaría 13CSI
- 

el código para 3 cuotas tradicionales con interés quedaría 3CCI
- 

el código para 6 cuotas MiPyME sin interés quedaría 16CSI
- 

el código para 6 cuotas tradicionales con interés quedaría 6CCI

Te dejamos un ejemplo para facilitar la comprensión:

Si en tu tienda online ofreces de 3 a 12 cuotas tradicionales sin interés para TVs, y 3 y 6 cuotas MiPyME sin interés para pequeños electrodomésticos, entonces:

- 

 para TVs tenés que utilizar el cc_code 3CSI-6CSI-9CSI-12CSI
- 

y para pequeños electrodomésticos el cc_code 13CSI-16CSI

***Cuando decimos "CON interés" nos referimos a que el usuario absorberá el costo financiero y en el caso de "SIN interés" el comercio lo hará.***

## Listado cc_codes

[Acá](https://docs.google.com/spreadsheets/d/1F89EGzymeOo7sa0Rq8NkQncrVvSNtTQ039GHJjNOK0k/edit?usp=sharing) podrás encontrar el listado de condiciones comerciales genéricas.

Todas las condiciones comerciales genéricas admiten el pago en 1 cuota sin interés.

Si la única financiación que querés ofreces es la de 1 cuota sin interés, deberás usar el código **1CSI**.

Si no encontrás listada la condición comercial genérica que precisas, envíanos un mail a [comercios@modo.com.ar](mailto:comercios@modo.com.ar) con el asunto **Solicitud condición comercial - Nombre de tu tienda** donde nuestro equipo de soporte está listo para asistirte.

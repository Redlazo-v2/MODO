# Plugins / VTEX / Información de la Transacción / Consumir info trx vía API

- URL: https://merchants.modo.com.ar/docs/ff312253-b256-4a26-bc3b-72e9fb0f1b3f
- Título: Consumir info trx vía API
- Actualizado: 2025-08-20T18:51:34.394Z

Para obtener los logs de una transacción en VTEX deberá ejecutar la API [*Payments Gateway API › Transaction Process › Payments Details*](https://developers.vtex.com/docs/api-reference/payments-gateway-api#get-/api/pvt/transactions/-transactionId-/payments/-paymentId-) y dentro del evento ***modopartnerar-connector-modo-v0 Callback ***en el campo ***message***** *****[authorizationConnectorResponse]*** se podrán visualizar la información del usuario y medio de pago utilizado en MODO Payments. 
![imagen](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5451513865/AD_4nXfhbcvQxCFDPAavQeseitAtPMk383pmSQZ6HkjmtHqzj01yn1v06Jh9unh0k640FYEkZ47MgB9uPZXgqf_yWfWu-Ji-rOBQp_wLAylsUqkl7wqSm6-cU488rXCMyR6WVY3-cNjE7l6F-Mf4P39h7-MKEcpt%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1730919155439&cacheVersion=1&api=v2&width=974&height=113)

Te dejamos [acá](https://merchants.modo.com.ar/docs/1dd1e5fc-b923-481e-b1d9-7d82f8ba4b00) la explicación de cada campo

# Botón de Pago (sdk) / Nuevo SDK v2 / Cambios v1 a v2 / Integración en el Frontend

- URL: https://merchants.modo.com.ar/docs/cbafe221-e156-4cb6-9845-e4305826fbcd
- Título: Integración en el Frontend
- Actualizado: 2025-09-26T19:34:58.363Z

El único cambio que hay que hacer en la [integración frontend](https://merchants.modo.com.ar/docs/0d7512a0-7e06-4745-998d-e563f445db07) es el siguiente:

- 

línea 21 del script, especificar `version: '2',`

```
<script>
       async function createPaymentIntention(){
           const res = await fetch('https://backend-de-la-tienda.com/api/modo-checkout', {
                   method: 'POST',
                   headers: {
                       'Content-Type': 'application/json'
                   },
                   body: JSON.stringify({price: 77 })
               }  
           );    
           const jsonRes = await res.json();
           return {
             checkoutId: jsonRes.id,
             qrString: jsonRes.qr,
             deeplink: jsonRes.deeplink,
           };
       }
        async function showModal() {
           const modalData = await createPaymentIntention();
           var modalObject = {
               version: '2',
               qrString: modalData.qrString,
               checkoutId: modalData.checkoutId,
               deeplink:  {
                   url: modalData.deeplink,
                   callbackURL: 'https://tiendadeprueba.com/checkout',
                   callbackURLSuccess: 'https://tiendadeprueba/thankyou'
               },
               callbackURL: 'https://tiendadeprueba/thankyou'
               refreshData: createPaymentIntention,
  	           onSuccess: function () { console.log('onSuccess') },
               onFailure: function () { console.log('onFailure') },
               onCancel: function () { console.log('onCancel') },
               onClose: function () { console.log('onClose') },
           }
           ModoSDK.modoInitPayment(modalObject);
       }
</script>
```

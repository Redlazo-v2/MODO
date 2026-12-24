# UX flujo de pago / Redirección a Site de pagos MODO

- URL: https://merchants.modo.com.ar/docs/e51e2f67-7698-4050-9fdc-781d419fc7c2
- Título: Redirección a Site de pagos MODO
- Actualizado: 2026-10-07T00:00:45.626Z

Cuando tu cliente elige pagar con MODO y avanza con el CTA de tu checkout, debe ser redirigido a [site.modo.com.ar](http://site.modo.com.ar). Ahí completa el pago y desde ahí vuelve a tu tienda. 

**El recorrido**

1. 

Tu cliente toca el botón de MODO en tu checkout.
1. 

Lo redirigimos a `site.modo.com.ar/checkout`. Es la misma URL en todos los dispositivos; lo que cambia es cómo se resuelve el pago.

![image-20261006-183048.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5447254019/image-20261006-183048.png?version=1&modificationDate=1791311452136&cacheVersion=1&api=v2&width=760&height=468)

![image-20261006-183217.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5447254019/image-20261006-183217.png?version=1&modificationDate=1791311540881&cacheVersion=1&api=v2&width=760&height=743)

1. 

Tu cliente elige medio de pago y cuotas dentro de su app.
1. 

Tu cliente ve el resultado del pago. Acá el recorrido se vuelve a bifurcar: en desktop el resultado se muestra en el Site, y en mobile se muestra dentro de la app.

**Pago exitoso**

****

****
![image-20261006-183453.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5447254019/image-20261006-183453.png?version=1&modificationDate=1791311696924&cacheVersion=1&api=v2&width=363&height=223)

![image-20261006-183615.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5447254019/image-20261006-183615.png?version=1&modificationDate=1791311777589&cacheVersion=1&api=v2&width=215&height=222)

| Desktop | Mobile |
| --- | --- |
| El success se da en el site y redirige automaticamente al callbackSuccess de tu tienda. | El Success sucede en la app que el usuario eligio para pagar, esta apunta al site de pagos para confirmar y validar al usuario, que es redirigido automaticamente al callbackSuccess |

**Lo que no está soportado**

- 

Embeber el Site en un iframe, un modal o un popup.
- 

Replicar el selector de apps o generar el QR por tu cuenta.
- 

Retener al cliente en tu sitio mientras paga.

El Site resuelve la interoperabilidad con las apps bancarias y el deeplink de cada una. Una implementación propia queda desactualizada cada vez que se suma o cambia un banco.

**Qué necesitás tener configurado**

- 

La URL de callback, para pago exitoso y para error. → [*Integración en el Backend - Creación de Payment Request*](https://merchants.modo.com.ar/docs/f6bc2e95-a4c3-47c4-8db9-de9d1e8d4024)
- 

El webhook con el que cerrás el pago. No uses el retorno del navegador para eso: tu cliente puede cerrar la pestaña antes de volver. →[*Integración en el Backend - Estados*](https://merchants.modo.com.ar/docs/1c827d46-cbb8-473e-a57a-ebaef881039e)

**El flujo con modal queda deprecado**

Hasta el **31/10/2026** sigue funcionando la experiencia anterior, con el modal y el QR embebido en la tienda. A partir de esa fecha deja de estar disponible. 

**El flujo con modal queda deprecado**

Hasta el **31/10/2026** sigue funcionando la experiencia anterior, con el modal y el QR embebido en la tienda. A partir de esa fecha deja de estar disponible.

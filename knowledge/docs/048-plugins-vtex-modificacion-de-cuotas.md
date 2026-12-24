# Plugins / VTEX / Modificación de cuotas

- URL: https://merchants.modo.com.ar/docs/eede28d2-3123-48dc-a789-12ae12912889
- Título: Modificación de cuotas
- Actualizado: 2025-11-11T17:22:54.087Z

Para modificar las cuotas que ofrecés con MODO en tu tienda online, deberás hacerlo modificando el **cc_code** dentro del [proveedor](https://merchants.modo.com.ar/docs/608c8ff7-298f-41e1-a35d-cb8412ffc63f) utilizando el [Listado de condiciones comerciales genéricas](https://merchants.modo.com.ar/docs/6c3328bb-2fce-40b0-a71c-ba48b1490e9d).

Recordá que el cc_code es el identificador que contiene la configuración de cuotas que el usuario va a ver dentro del flujo de pago al momento de escanear el QR.

Una vez que elegiste el cc_code que contiene las cuotas que querés ofrecer, seguí estos pasos:

Entrá al Administrador de VTEX en **Configuración de la Tienda > Pagos > Proveedores**. 

Buscá el** Proveedor **que configuraste previamente cuando configuraste MODO por primera vez. 
![image-20250707-183750.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6015647892/image-20250707-183750.png?version=1&modificationDate=1751913477852&cacheVersion=1&api=v2&width=760&height=232)

Hace click sobre el mismo
![image-20250707-184325.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6015647892/image-20250707-184325.png?version=1&modificationDate=1751913810227&cacheVersion=1&api=v2&width=548&height=366)

Vas a ingresar a editar los detalles del mismo.
![image-20250707-184353.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6015647892/image-20250707-184353.png?version=1&modificationDate=1751913838261&cacheVersion=1&api=v2&width=532&height=483)

Acá tenés que editar la información que hay en el campo STORE ID. 

Hay un código que se conforma de la siguiente manera: **processor_code**.**cc_code**.

El processor_code, el que figura como Pxxxx, no lo tenés que cambiar.

Solo tenés que cambiar lo que se encuentra a la derecha del “.” que es el cc_code.

No te olvides de guardar los cambios efectuados.

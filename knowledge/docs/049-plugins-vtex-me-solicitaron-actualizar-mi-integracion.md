# Plugins / VTEX / Me solicitaron actualizar mi integración

- URL: https://merchants.modo.com.ar/docs/0b38429c-3636-48cd-afac-d756a5b37829
- Título: Me solicitaron actualizar mi integración
- Actualizado: 2025-11-11T17:22:42.294Z

Antes de iniciar con la actualización, deberás validar si hacen uso de la [información de la transacción vía la API de VTEX](https://merchants.modo.com.ar/docs/ff312253-b256-4a26-bc3b-72e9fb0f1b3f). Esto es porque se modificó el nombre del campo **realQuantity** a **real_quantity**.

También deberás validar si consumen nuestra API para Obtener información del pago. Esto es porque:

- 

se modificaron las URLs del servicio de [Autenticación (token)](https://merchants.modo.com.ar/docs/ae9bf7c2-01cb-4107-9147-9649882bc5c0) y el de [Obtener información del pago](https://merchants.modo.com.ar/docs/c92235e1-0632-44fe-b0b5-2080a491cbf7). Acá dejamos [detalle del cambio](https://merchants.modo.com.ar/docs/ed0d5c41-ffcd-4403-902e-bebdacc5f61c).
- 

se modificó cómo se accede a varios de los campos, se deprecaron algunos que no hacían al detalle del pago, y cambió el nombre de algunos ya que se normalizó todo lo que estaba en lower camel case a snake case. Acá dejamos [detalle del cambio](https://merchants.modo.com.ar/docs/dae2b1bc-3f02-4b5e-9172-95b78230eeaf).

Validá con el equipo de tecnología esto mismo para evitar problemas en la conciliación de las transacciones por fuera de VTEX.

Si estás ok con esto, podés continuar con la solicitud de reemplazar tu **viejo storeId** por un nuevo código formado por el **processor_code.cc_code**. Deberás seguir estos pasos.

Recordemos que:

- 

El **processor_code** es es el identificador que contiene la configuración del gateway de pago que permite que se procese la transacción de forma correcta.
- 

El **cc_code** es el identificador que contiene la configuración de cuotas que el usuario va a ver dentro del flujo de pago al momento de escanear el QR.

Entrá al Administrador de VTEX en **Configuración de la Tienda > Pagos > Proveedores**. 

Buscá el** Proveedor **que configuraste previamente cuando configuraste MODO por primera vez. 
![image-20250707-183750.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6027247617/image-20250707-183750.png?version=1&modificationDate=1752498533417&cacheVersion=1&api=v2&width=760&height=232)

Hace click sobre el mismo.
![image-20250714-133644.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6027247617/image-20250714-133644.png?version=1&modificationDate=1752500210171&cacheVersion=1&api=v2&width=584&height=389)

Vas a ingresar a editar los detalles del mismo.
![image-20250714-133728.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6027247617/image-20250714-133728.png?version=1&modificationDate=1752500252828&cacheVersion=1&api=v2&width=552&height=497)

Acá tenés que editar la información que hay en el campo **STORE ID**. 

Actualmente debés tener un código formado por varias letras y números. Si este coincide con el que te llegó por mail, entonces deberás reemplazarlo por el nuevo ID que te indicamos.
![image-20250714-134142.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6027247617/image-20250714-134142.png?version=1&modificationDate=1752500507589&cacheVersion=1&api=v2&width=552&height=172)

![image-20250714-133806.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6027247617/image-20250714-133806.png?version=1&modificationDate=1752500289882&cacheVersion=1&api=v2&width=558&height=506)

No te olvides de guardar los cambios efectuados.

⚠️ **Nota:** para modificar las cuotas que ofrecés con MODO en tu tienda online de forma independiente, deberás hacerlo modificando el **cc_code** acá mismo. Te dejamos un [instructivo](https://merchants.modo.com.ar/docs/eede28d2-3123-48dc-a789-12ae12912889) de cómo hacerlo.

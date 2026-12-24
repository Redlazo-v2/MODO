# Plugins / VTEX / Condiciones comerciales y cuotas por categorías

- URL: https://merchants.modo.com.ar/docs/0f904422-be51-491e-9bd2-50533a7b90f0
- Título: Condiciones comerciales y cuotas por categorías
- Actualizado: 2026-04-27T21:49:52.477Z

## **Resumen**

Cuando creas un **Nuevo Proveedor** en VTEX, y especificaste una determinada combinación de **processor_code.cc_code**, la misma dentro de su configuración las cuotas, medios de pago y el gateway de pago que permiten que se procese la transacción de forma correcta.

Por ende, cada Proveedor en VTEX (Afiliación de Gateway) tiene dentro de su configuración las cuotas disponibles. Por esto mismo es necesario que se lo vincule en **Condiciones de pagos **en VTEX y luego asociarlo a la condición/política comercial de los productos o categorías a la cual queremos que aplique esta configuración de cuotas.

**processor_code.cc_code = Configuración de Cuotas, Medios de pago y Gateway de pago. **

## **Detalle**

Si querés ofrecer distintas opciones de cuotas por diversas condiciones/políticas comerciales, vas a tener que dar de alta la cantidad de proveedores (y condiciones de pago) como la cantidad de distintas opciones de cuotas según condiciones/políticas comerciales que quieras ofrecer.

Por ejemplo, si en tu sitio tenés 12 cuotas sin interés para todos tus productos nacionales y querés ofrecer únicamente 3 cuotas sin interés para productos importados, vas a tener que dar de alta 2 proveedores distintos, y a cada uno asociar una condición de pago con sus respectivas condiciones especiales. 
![image-20250605-161009.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957320705/image-20250605-161009.png?version=1&modificationDate=1749139815172&cacheVersion=1&api=v2&width=960&height=386)

En este caso, hay dados de alta dos proveedores distintos cada uno con su **processor_code.cc_code** correspondiente.

Proveedor **MODO Productos Nacionales** con processor_code.cc_code = P1000.3CSI-6CSI-12CSI
![image-20250605-161155.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957320705/image-20250605-161155.png?version=1&modificationDate=1749139918716&cacheVersion=1&api=v2&width=760&height=509)

Proveedor **MODO Productos Importados** con processor_code.cc_code = P1000.3CSI
![image-20250605-161353.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957320705/image-20250605-161353.png?version=1&modificationDate=1749140037174&cacheVersion=1&api=v2&width=760&height=502)

Una vez dadas de alta dos condiciones de pago distintas, cada una estará  asociada a su proveedor correspondiente.

La condición de pago **MODO Productos Nacionales 12 sin interés** está asociado al proveedor **MODO Productos Nacionales** y tiene aplicada una condición comercial para que solo se muestre para Productos Nacionales.

Configuramos que aplique para cuando el porcentaje dee SKU de esta condición es mayor que 2%.
![image-20251106-215937.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957320705/image-20251106-215937.png?version=1&modificationDate=1762466388754&cacheVersion=1&api=v2&width=946&height=442)

La condición de pago **MODO Productos Importados 3 sin interés** está asociado al proveedor **MODO Productos Importados** y tiene aplicada una condición comercial para que solo se muestre para Productos Importados.

Configuramos que aplique para cuando el porcentaje dee SKU de esta condición es mayor que 1%.
![image-20251106-220000.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957320705/image-20251106-220000.png?version=1&modificationDate=1762466413809&cacheVersion=1&api=v2&width=970&height=456)

La configuración resultante quedaría así:

![image-20251106-220638.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957320705/image-20251106-220638.png?version=1&modificationDate=1762466810821&cacheVersion=1&api=v2&width=964&height=602)

## **Cómo evalúa VTEX cuándo aplica una condición comercial?**

Cuando se asocien condiciones comerciales en las condiciones de pago, hay que entender cómo es que VTEX evalúa el carrito para definir qué condición comercial aplica, y por ende qué condición de pago.

VTEX lo explica en su [propia documentación](https://help.vtex.com/es/tutorial/condiciones-especiales--tutorials_456), pero te lo resumimos acá para que lo puedas entender mejor.

Este criterio es el porcentaje de productos de las categorías configuradas incluídas en el carrito. Cuando el porcentaje de productos de dichas categorías del carrito es mayor al porcentaje configurado en la condición comercial, entonces aplica la misma.

Tener en cuenta que ante mayor porcentaje configurado en una condición comercial, menor probabilidad de aplicarse a un carrito de compra.

Ejemplo práctico

La condición comercial Productos Nacionales tiene configurado un 20% en la condición de pago.

La condición comercial Productos Importados tiene configurado un 10% en la condición de pago.

Carrito de compra:

1 producto nacional por un valor de $9.500

1 producto importado por un valor del $500

Monto total del carrito $10.000

Del carrito, el 95% corresponde a productos nacionales y el 5% a productos importados.

Para este carrito aplica la condición comercial Productos Nacionales ya que la misma necesita al menos un 20% de productos nacionales en el carrito. El 95% de los productos del carrito corresponden a productos nacionales.

No aplica la condición comercial Productos Importados, ya que el carrito tendría que tener un 10% o más de productos importados, y solo tiene un 5%.

⚠️ **Es importante tener en cuenta:** 

- 

Si para un carrito no aplican condiciones de pago para el método de pago MODO, no se va a generar el QR, y por ende el usuario no va a poder pagar.
Por esto mismo, la recomendación es tener configuraciones de condiciones de pago con condiciones comerciales con porcentajes escalonados.
- 

Tal como lo indica la documentación oficial de VTEX, cuando un carrito contiene varios SKUs a los que aplican condiciones de pago distintas (una por SKU), prevalece la condición de pago asociada al producto de menor valor unitario.
- 

Si a un carrito con un único SKU le aplican varias condiciones de pago, prevalece la que esté última en el orden de prioridad del panel. Es decir, la última que haya sido activada.

De requerir más opciones de cuotas para nuevas condiciones/políticas comerciales, te invitamos a que revises la sección de [**Listado de condiciones comerciales genéricas**](https://merchants.modo.com.ar/docs/6c3328bb-2fce-40b0-a71c-ba48b1490e9d).

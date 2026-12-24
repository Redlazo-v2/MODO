# Plugins / Magento / Nueva v3.0.0 / Condiciones comerciales y cuotas por categorías

- URL: https://merchants.modo.com.ar/docs/c523d3d9-8d1e-4ff7-b8ee-0d67bb5c74c4
- Título: Condiciones comerciales y cuotas por categorías
- Actualizado: 2025-12-31T17:31:12.804Z

Este feature te permite ofrecer distintas opciones de cuotas por diversas condiciones comerciales, o bien por grupos de categorías.

Para esto, vas a tener que configurar desde el backoffice de **Magento** a qué condición comercial o grupo de categorías corresponde cada **cc_code**. De esta manera, van a aplicar diferentes configuraciones de cuotas y medios de pago según la configuración que realices.

Por ejemplo, si en tu sitio tenés 12 cuotas sin interés para todos tus productos nacionales y querés ofrecer únicamente 3 cuotas sin interés para productos importados, vas a tener que contar con 2 **cc_codes**, y para cada uno configurar las diferentes categorías de productos a las que aplican. 

# **Configuración condiciones comerciales**

Una vez que hayas iniciado sesión en el backoffice de tu tienda, sobre el panel derecho hace click sobre el plugin de **MODO** y luego en **Commercial Conditions**.
![image-20251231-172855.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044647934/image-20251231-172855.png?version=1&modificationDate=1767202223298&cacheVersion=1&api=v2&width=309&height=298)

Dentro de la sección, vas a tener que elegir a qué store corresponde la configuración deseada.
![image-20250813-181513.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044647934/image-20250813-181513.png?version=1&modificationDate=1755108916515&cacheVersion=1&api=v2&width=760&height=95)

Una vez elegida, vas a poder crear nuevas condiciones comerciales. Siempre vas a ver una condición comercial ya creada y activa, la cual denominamos como condición comercial por defecto.
![image-20250813-182709.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6044647934/image-20250813-182709.png?version=1&modificationDate=1755109633543&cacheVersion=1&api=v2&width=760&height=144)

Esta condición comercial por defecto va a estar siempre activa, y no se van a poder configurar ningún otro tipo de parámetros excepto por el **Título**. El mismo siempre viene con el valor **DEFAULT** configurado.

### **Actualización condición comercial por defecto.**

Para actualizarla, es necesario modificar el **procesor_code** y **cc_code** configurado en la sección de [**Credenciales**](https://merchants.modo.com.ar/docs/aac6aa6b-24e6-4db5-b504-a1667a913856) dentro del plugin de MODO.

Una vez guardado el cambio, para que se aplique la nueva condición comercial por defecto, es necesario ingresar nuevamente a la vista de **Commercial Conditions **haciendo click sobre el plugin de **MODO **sobre el panel derecho.

### **Nueva condición comercial.**

En el caso que se requiera crear una nueva condición comercial, se debe hacer a través del botón **New Condition**.

Para que quede activa, deberás configurar los parámetros de la misma, sin olvidar dejarla activa.

## **Parámetros configurables.**

Los parámetros que se pueden configurar en una nueva condición comercial, o bien editar en una existente, son los siguientes:

### **Processor code:** 

Vas a completar con el processor_code que te compartimos desde MODO al momento de enviarte tus credenciales.

### **Cc code:** 

En la sección [**Listado de condiciones comerciales genéricas**](https://merchants.modo.com.ar/docs/4bdab7cd-c89a-43f6-8610-bb882395e2e8) vas a encontrar todos los **cc_codes** que están disponibles para utilizar. El mismo hace referencia a la financiación que van a seleccionar todos los usuarios a los que aplique dicha condición comercial.

### **Título:** 

Es la descripción del medio de pago que verán tus clientes en el checkout de aplicar dicha condición comercial.

Te recomendamos especificar la máxima cantidad de cuotas sin interés configuradas en el cc_code para que tus compradores lo sepan. Ejemplo: “Hasta 6 cuotas sin interés”.
![imagen](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdtv_GjshsI_OwL9KBCS5ZK9ar6YS1W5LKvE8m7yC6CiJyVEE-jt7pzAJIQppSXF399Gbv518zoX2PW-pL8EzmgST78T_KsNrf-3Vq5qxufoqRrSVsxyvIyxHIAa9qWL5mxUPpB?key=sl4NcCHvOy4EU-lPfqJdKeqO)

El logo de MODO y el copy PAGÁ CON TU APP BANCARIA es fijo y se muestra para todas las condiciones comerciales.

Si este campo se lo configura con el valor **DEFAULT**, entonces no se mostrará en el checkout.

### **Categorías:**

Son los IDs de las categorías para las cuales va a aplicar dicha condición comercial.

Si no recordás cómo crear categorías, te dejamos [acá](https://merchants.modo.com.ar/docs/c66ece06-daf6-444f-9e82-7b6377bc762d) el paso a paso.

Se tienen que especificar los IDs de las categorías a las cuales están vinculadas los productos. Veamos un ejemplo.

- 

Categoría Pantalones - ID 1

  - 

Producto Pantalón tiro bajo
  - 

Producto Pantalón tiro alto
  - 

Subcategoría Tiro bajo - ID 10

    - 

Producto Pantalón tiro bajo

  - 

Subcategoría Tiro alto - ID 11

    - 

Producto Pantalón tiro alto

- 

Categoría Buzos - ID 2

En este caso, si querés que una condición comercial aplique para todo tipo de pantalones, debés usar el ID de categoría nro 1.

Ahora bien, si querés que una condición comercial aplique únicamente para pantalones tiro bajo, debés usar el ID de categoría nro 10.

### **Peso:**

Este campo tiene 2 usos según como se configure la condición comercial.

Es un campo obligatorio que se configura de la siguiente manera:

- 

si la condición comercial tiene al menos una categoría definida, el valor debe ser mayor a 0 y menor o igual a 100.
- 

 si la condición comercial no tiene categoría definida, el valor puede ser igual o mayor a 0 y menor o igual a 100.

- 

**Peso en condiciones comerciales con categorías configuradas.**

Cuando la condición comercial tiene categorías configuradas, el peso es un criterio que se utiliza para definir si esta condición se aplica al momento de pagar por el usuario.

Este criterio es el porcentaje de productos de las categorías configuradas incluídas en el carrito. Cuando el porcentaje de productos de dichas categorías del carrito es mayor o igual al porcentaje configurado en la condición comercial, entonces aplica la misma.

Tener en cuenta que ante mayor peso configurado en una condición comercial, menor probabilidad de aplicarse a un carrito de compra.

Ejemplo práctico

La condición comercial ID 2 aplica para la categoría ID 46 (remeras) con un peso del 10%

La condición comercial ID 5 aplica para la categoría ID 45 (pantalones) con un peso del 90%

Carrito de compra:

1 pantalón por un valor de $8.000

1 remera por un valor del $2.000

Monto total del carrito $10.000

Del carrito, el 20% corresponde a productos de la categoría ID 46 (remeras) y el 80% a productos de la categoría ID 45 (pantalones).

Para este carrito aplica la condición comercial ID 2 ya que la misma necesita al menos un 10% de productos que correspondan a la categoría ID 46 (remeras). El 20% de los productos del carrito corresponden a productos de la categoría ID 46 (remeras)

No aplica la condición comercial ID 4, ya que el carrito tendría que tener un 90% o más de productos que correspondan a la categoría ID 45 (pantalones), y solo tiene un 80%.

- 

**Peso para desempatar cuando aplica más de una condición comercial a un carrito de compra.**

Como podrán ver en la sección [MODO Checkout / Definición ante condiciones coincidentes](https://merchants.modo.com.ar/docs/bf846136-fd47-4e0c-b923-fc4f51656013), existe la posibilidad de configurar que ante la posibilidad de que aplique más de una condición comercial a un carrito de compra, aplique la condición comercial que tiene mayor o menor peso configurado. Pudiendo ser condiciones comerciales con o sin categorías configuradas.

Tené en cuenta que en el caso de hayas configurado alguna de estas dos opciones y no que aplique la condición comercial default, y se dé el caso en que aplique más de una condición comercial que tengan el mismo peso configurado, entonces se va a mostrar aquella cuyo ID de condición comercial sea menor.

Ejemplo práctico

Se configuró que ante empate de condiciones comerciales a aplicar a un carrito de compra, gane la de mayor peso configurado.

La condición comercial ID 2 aplica para los días sábados con un peso del 10%

La condición comercial ID 5 aplica para compras mayores a $9.000 los días sábados con un peso del 90%

Carrito de compra de un día sábado:

1 pantalón por un valor de $8.000

1 remera por un valor del $2.000

Monto total del carrito $10.000

Para este carrito aplica la condición comercial ID 2 ya que la misma aplica para todos los carritos de compra de los días sábados.

A su vez, también aplica la condición comercial ID 5 por ser día sábado y por ser un carrito superior a los $9.000.

Ahora bien, por cómo se configuró ante un empate de condiciones comerciales, terminaría aplicando en el CHO la condición comercial ID 5 por tener un peso configurado superior al de la condición comercial ID 2.

### **Fecha desde y hasta:**

Son las fechas para las cuáles va a aplicar la condición comercial.

Ambos campos son incluyentes. Por esto mismo no deben existir dos condiciones comerciales que se pisen en cuanto a los intervalos definidos.

Se usa la fecha y hora del navegador del cliente para hacer esta comprobación.

Ejemplo práctico

La condición comercial ID 2 aplica para fecha desde 01/01/2025 hasta 31/01/2025

La condición comercial ID 5 aplica para fecha desde 31/01/2025

Esto no es recomendable ya que para la fecha 31/01/2025 aplicarían ambas condiciones comerciales. Debería de configurarse de la siguiente manera.

La condición comercial ID 2 aplica para fecha desde 01/01/2025 hasta 31/01/2025

La condición comercial ID 5 aplica para fecha desde 01/02/2025

Ahora sí para la fecha 31/01/2025 aplicaría únicamente la condición comercial ID 2.

### **Monto desde y hasta:**

Son los montos del carrito para los cuáles va a aplicar la condición comercial.

Ambos campos son incluyentes. Por esto mismo no deben existir dos condiciones comerciales que se pisen en cuanto a los intervalos definidos.

El monto es a nivel total del carrito (con cupones de descuentos, costos de envíos, etc).

Si se lo deja con los valores por defecto, $0, entonces no va a tener efecto alguno.

Ejemplo práctico

La condición comercial ID 2 aplica para montos hasta $8.000

La condición comercial ID 5 aplica para montos desde $8.000

Esto no es recomendable ya que para carritos con un monto total de $8.000 aplicarían ambas condiciones comerciales. Debería de configurarse de la siguiente manera.

La condición comercial ID 2 aplica para montos hasta $8.000

La condición comercial ID 5 aplica para montos desde $8.001

Ahora sí para carritos con un monto total de $8.000 aplicaría únicamente la condición comercial ID 2.

### **Días de aplicación:**

Son los días de la semana y fin de semana para los cuáles va a aplicar la condición comercial. 

### **Estado (activo si/no):**

Indica si la condición comercial se encuentra activa o no. Si el estado es No, entonces no va a a aplicar nunca en el CHO de la tienda.

# Plugins / VTEX / Instalación

- URL: https://merchants.modo.com.ar/docs/608c8ff7-298f-41e1-a35d-cb8412ffc63f
- Título: Instalación
- Actualizado: 2025-07-07T15:18:50.575Z

El primer paso es contar con las credenciales de MODO. Si todavía no las tenés, completá este [formulario](https://docs.google.com/forms/d/e/1FAIpQLSe9o35wlVaSLyxFETiLCYo2vpfWceuHYLxvbkA3D2URvpbWEA/viewform) para recibirlas. En 48 hs el equipo de MODO te proporcionará una credencial denominada **processor_code** que te servirá para activar la afiliación de gateway (proveedores) de MODO en VTEX.

En la sección [**Listado de condiciones comerciales genéricas**](https://merchants.modo.com.ar/docs/6c3328bb-2fce-40b0-a71c-ba48b1490e9d), te explicamos qué es el **processor_code** y vas a encontrar todos los **cc_codes** que están disponibles para utilizar.

Cuando tengas el processor_code, entrá al Administrador de VTEX en **Configuración de la Tienda > Pagos > Proveedores** para ingresar las credenciales. Podés encontrar  los detalles sobre la creación de un nuevo proveedor de pagos en este [link](https://help.vtex.com/en/tutorial/registering-gateway-affiliations--tutorials_444). 

Creá un **Nuevo Proveedor**, desde el botón azul a la derecha de la pantalla y buscá **MODO**. 
![image-20250605-154158.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-154158.png?version=1&modificationDate=1749138122753&cacheVersion=1&api=v2&width=760&height=279)

![image-20250605-153626.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-153626.png?version=1&modificationDate=1749137789235&cacheVersion=1&api=v2&width=507&height=352)

⚠️ **Nota:** tené en cuenta que de los datos solicitados, únicamente tenés que ingresar el **STORE ID** (anteúltimo campo). Los demás campos los tenés que dejar en blanco.

Acá tenés que completar con el **processor_code** que te compartimos desde MODO y el [**cc_code**](https://merchants.modo.com.ar/docs/6c3328bb-2fce-40b0-a71c-ba48b1490e9d) que querés utilizar.

El campo STORE ID lo vas a tener que completar de la siguiente manera: **processor_code**.**cc_code**
![image-20250605-152245.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-152245.png?version=1&modificationDate=1749136969819&cacheVersion=1&api=v2&width=520&height=643)

Para finalizar, tenés que guardar los datos ingresados para poder avanzar. Una vez guardado el nuevo proveedor de pago, te aparecerá un aviso donde deberás instalar la aplicación de MODO.

⚠️ **Importante**: recordá que el campo **Activar modo de prueba** es para cuando estás especificando un storeId de test. Si ya estás listo para ingresar el de producción y que tus clientes puedan elegir MODO como medio de pago, dejalo sin tildar.

## **Instalar MODO en tu tienda**

Después de guardar el nuevo proveedor de pago, con el aviso de color amarillo o naranja en la pantalla, vas a poder instalar la app de **Connector** **MODO** en caso de que no esté instalada por defecto.
![image-20250605-153154.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-153154.png?version=1&modificationDate=1749137518195&cacheVersion=1&api=v2&width=760&height=128)

![image-20250605-153236.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-153236.png?version=1&modificationDate=1749137559914&cacheVersion=1&api=v2&width=760&height=316)

![image-20250605-153301.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-153301.png?version=1&modificationDate=1749137584916&cacheVersion=1&api=v2&width=760&height=302)

![image-20250605-153322.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-153322.png?version=1&modificationDate=1749137605932&cacheVersion=1&api=v2&width=760&height=216)

⚠️ **Nota: **en caso de que no te aparezca la leyenda para instalar la App de MODO, lo podés hacer a través de **Apps > Gestión de Aplicaciones **en el backoffice de VTEX.

Una vez creado el proveedor de pago MODO y de instalar la App de MODO Payments en VTEX (afiliación de gateway), tenés que ingresar a “Configuración de la tienda” > “Pago” > “Configuración” para crear una nueva condición de pago. 
![imagen](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/AD_4nXdiissISmUfs5pgpDHVDuSiQVA35Rn0MMpwl7CTh_7DK7BEDE8FTfQ1xZ6ixTuwfAj3Lkpg5b-0_Vd0C2MN-9lar7Y4Izcs3gXwyZXizGYw2NtCx2oE6VSra5Tc6SYX8LoLrU-w4yNNRWcodA1J6J2kYbM%3Fkey=2czX6fbYvmQ5mnQ_WA-l6w?version=1&modificationDate=1749069463110&cacheVersion=1&api=v2&width=939&height=457)

Entrá al ➕  verde que está arriba a la derecha y  buscá **MODO** en el listado. En caso de que quieras obtener más información sobre condiciones de pago, te dejamos el link a la [documentación oficial de VTEX](https://help.vtex.com/es/tutorial/how-to-configure-payment-conditions--tutorials_455?&utm_source=autocomplete).
![image-20250605-153851.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-153851.png?version=1&modificationDate=1749137935995&cacheVersion=1&api=v2&width=760&height=408)

![image-20250605-153934.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-153934.png?version=1&modificationDate=1749137978194&cacheVersion=1&api=v2&width=760&height=332)

Una vez que ingreses, tenés que asignarle un nombre a la condición de pago (MODO),activar el botón de **STATUS** y configurar el proveedor asociado a esta nueva condición de pago (va a ser el proveedor que diste de alta anteriormente)
![image-20250605-154006.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5957255189/image-20250605-154006.png?version=1&modificationDate=1749138009381&cacheVersion=1&api=v2&width=760&height=326)

⚠️ **Nota:** deberás dejar la condición de pago en **Al contado **ya que con el **cc_code** que especificaste en los pasos anteriores ya sabemos qué tipos de cuotas querés ofrecer en tu sitio**.**

En caso de querer configurar distintas opciones de cuotas por diferentes condiciones/políticas comerciales, te recomendamos leer la sección [**Condiciones comerciales y cuotas por categorías**](https://merchants.modo.com.ar/docs/0f904422-be51-491e-9bd2-50533a7b90f0).

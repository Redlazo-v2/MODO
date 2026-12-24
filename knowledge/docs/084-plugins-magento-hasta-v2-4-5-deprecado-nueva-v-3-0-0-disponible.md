# Plugins / Magento / Hasta v2.4.5 Deprecado / Nueva v.3.0.0 disponible

- URL: https://merchants.modo.com.ar/docs/29394622-8c7e-410e-a446-6cd1c2a306b1
- Título: Nueva v.3.0.0 disponible
- Actualizado: 2026-01-06T14:12:56.312Z

Hasta las versiones 2.4.5 inclusive de nuestro plugin para plataforma Magento están **deprecadas**. Esto significa que:

- 

**Va a seguir funcionando** para las integraciones existentes **hasta fines Enero 2026**.
- 

**No se recomienda usarla para nuevos desarrollos**.
- 

Todas las **nuevas integraciones deben realizarse con la versión 3.0.0** del plugin, que incorpora mejoras clave en flexibilidad, autonomía y capacidad de configuración.

 

⚠️  **Importante:** Si ya estás usando algunas de las versiones hasta la 2.4.5 inclusive, es necesario migrar de inmediato para asegurar continuidad a futuro.

### ¿Qué sumamos en la v3.0.0?

- 

Deja de existir el identificador `storeId`, que se lo reemplaza por el `processor_code` y `cc_code`.
El `storeId` era un campo que centralizaba tanto las credenciales del gateway de pago como la configuración de las condiciones comerciales (financiación).
Ahora separamos esas configuraciones en dos campos:

  - 

`processor_code`: lo brinda MODO y permite identificar las credenciales del gateway de pago.
  - 

`cc_code`: lo definen ustedes, según la financiación que quieran ofrecer. Pondremos a disposición un listado de condiciones comerciales genéricas para que puedan elegir sin necesidad de gestión adicional.

- 

Implementación de roles de acceso para acceder a Configuraciones y/o condiciones comerciales dentro del backend de la tienda Magento.
- 

Mejora en la UX y en la regeneración de código QR al momento del pago.
- 

Incorporación de Logs avanzados sobre la selección de condiciones comerciales.

📘 Para empezar con la integración en v3.0.0, consultá la guía de [**Inicio rápido**](https://merchants.modo.com.ar/docs/b9d3aadd-3024-4594-b089-d1700dbc1f9d).

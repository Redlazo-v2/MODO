# Plugins / Magento / Nueva v3.0.0 / Configuración del módulo / MODO Checkout / Cancelación automática de órdenes

- URL: https://merchants.modo.com.ar/docs/73931ca3-eec8-4c96-bd8d-0ce3eb889fd9
- Título: Cancelación automática de órdenes
- Actualizado: 2025-12-31T14:25:57.850Z

Permite habilitar o desactivar la cancelación automática de órdenes.

**En qué consiste la cancelación automática de órdenes?**

Cuando tus clientes crean una orden y eligen pagar con MODO, internamente se genera una intención de pago, lo cual hace que se cree la orden en el backoffice de tu tienda, en el estado 

que configuraste inicialmente.

Dado que el cliente al momento de pagar puede cerrar el modal de MODO y seleccionar nuevamente pagar con MODO, se pueden generar múltiples intenciones de pago asociadas a una orden.

Cada 5 minutos se ejecuta un cron que evalúa todas las órdenes de MODO cuyo pago no haya sido aprobado y/o rechazado.

De cada órden se evalúa la última intención de pago generada y si  tiene un lapso mayor o igual a 13 min sin haber sido aprobada o rechazada se cambia el estado de las mismas en el backoffice al estado que configuraste para órdenes abandonadas.

Se genera la reincorporación de los productos a sus respectivos stocks.

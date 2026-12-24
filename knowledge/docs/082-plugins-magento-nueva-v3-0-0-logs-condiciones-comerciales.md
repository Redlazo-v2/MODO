# Plugins / Magento / Nueva v3.0.0 / Logs condiciones comerciales

- URL: https://merchants.modo.com.ar/docs/da7824f6-59fd-4ff8-a7f3-a8bcd54a1f02
- Título: Logs condiciones comerciales
- Actualizado: 2025-12-31T17:42:25.265Z

Se podrá acceder a logs de condiciones comerciales. Esto significa que se podrá revisar por qué, para un determinado carrito para el que el usuario decidió abonar con MODO, aplicó determinada condición comercial.

Para acceder a esta configuración, sobre el panel derecho hace click sobre el plugin de **MODO** y luego en **Log**.
![image-20251231-172855.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6226673665/image-20251231-172855.png?version=1&modificationDate=1767202140401&cacheVersion=1&api=v2&width=298&height=288)

Cada una de las filas que encuentres es un carrito que algún usuario quiso abonar con cualquiera de los métodos de pago disponibles.
![image-20251231-172353.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/6226673665/image-20251231-172353.png?version=1&modificationDate=1767201837672&cacheVersion=1&api=v2&width=760&height=213)

Aquellos que se hayan querido abonar con MODO, van a contar con mayor información.

Esta funcionalidad viene apagada por defecto. En la sección [Test & Debug](https://merchants.modo.com.ar/docs/7cf0c2f4-8b4f-433c-8a14-91ecd48ab24d) se explica cómo activarla.

**Información disponible para carritos MODO:**

- 

**total_conditions.items: **son las condiciones comerciales que se encontraban configuradas al momento de hacer checkout del carrito.
- 

**selected_conditions:** es la condición comercial ganadora para el carrito, es decir con la que el usuario iba a poder abonar el carrito.
- 

**condition_arbiter**: es el valor del campo [definición ante condiciones coincidentes](https://merchants.modo.com.ar/docs/bf4816b0-f3a0-40fc-8e89-7d80efbd824c) que se encontraba configurado al momento de hacer checkout del carrito.
- 

**quote:** información global del carrito.
- 

**quote_items:** información de los productos del carrito, con detalle de precio, cantidad y categorías asociadas.

**Ejemplo de log de condiciones comerciales**

```
{
  "data": {
    "total_conditions": {
      "totalRecords": 2,
      "items": [
        {
          "entity_id": "42",
          "cc_code": "1CSI",
          "processor_code": "P1182",
          "store_id": "1",
          "title": "Default",
          "categories": null,
          "weight": "100",
          "date_from": null,
          "date_to": null,
          "amount_from": "0.0000",
          "amount_to": "0.0000",
          "monday": "1",
          "tuesday": "1",
          "wednesday": "1",
          "thursday": "1",
          "friday": "1",
          "saturday": "1",
          "sunday": "1",
          "is_active": "1",
          "created_at": "2025-12-19 15:15:04",
          "update_time": "2025-12-19 15:15:04",
          "is_default": "1"
        },
        {
          "entity_id": "44",
          "cc_code": "3CSI",
          "processor_code": "P1182",
          "store_id": "1",
          "title": "Hasta 3CSI en remeras",
          "categories": "3",
          "weight": "70",
          "date_from": null,
          "date_to": null,
          "amount_from": "0.0000",
          "amount_to": "0.0000",
          "monday": "1",
          "tuesday": "1",
          "wednesday": "1",
          "thursday": "1",
          "friday": "1",
          "saturday": "1",
          "sunday": "1",
          "is_active": "1",
          "created_at": "2025-12-31 17:26:06",
          "update_time": "2025-12-31 17:26:06",
          "is_default": "0"
        }
      ]
    },
    "selected_conditions": {
      "entity_id": "44",
      "cc_code": "3CSI",
      "processor_code": "P1182",
      "store_id": "1",
      "title": "Hasta 3CSI en remeras",
      "categories": "3",
      "weight": "70",
      "date_from": null,
      "date_to": null,
      "amount_from": "0.0000",
      "amount_to": "0.0000",
      "monday": "1",
      "tuesday": "1",
      "wednesday": "1",
      "thursday": "1",
      "friday": "1",
      "saturday": "1",
      "sunday": "1",
      "is_active": "1",
      "created_at": "2025-12-31 17:26:06",
      "update_time": "2025-12-31 17:26:06",
      "is_default": "0"
    },
    "condition_arbiter": "HIGH"
  },
  "quote": {
    "quote_id": "99",
    "store_id": 1,
    "customer_id": "4",
    "subtotal": "200.0000",
    "grand_total": "205.0000",
    "discount_total": 0,
    "coupon_code": null,
    "created_at": "2025-12-30 12:27:10",
    "last_updated": "2025-12-31 17:22:44",
    "items": [
      {
        "sku": "Remera Azul",
        "name": "Remera Azul",
        "price": "200.0000",
        "qty": 1,
        "discount_amount": "0.0000",
        "categories": [
          {
            "id": "3",
            "name": "Remeras"
          }
        ]
      }
    ]
  }
}
```

# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Frontend

- URL: https://merchants.modo.com.ar/docs/0d7512a0-7e06-4745-998d-e563f445db07
- Título: Integración en el Frontend
- Actualizado: 2026-10-13T18:56:19.672Z

En esta sección se explican los requisitos técnicos para integrar el Botón de Pago de MODO desde el frontend de la tienda.

La integración se realiza **redirigiendo al comprador al site de pagos de MODO**: una pantalla alojada y mantenida por MODO donde el comprador completa el pago. El checkout de la tienda no embebe ningún componente ni script de MODO; solo genera un payment request, redirige al comprador y recibe el retorno en una URL propia.

El flujo completo es:
![image-20261013-170043.png](https://play-sistemico.atlassian.net/wiki/download/thumbnails/5870682113/image-20261013-170043.png?version=1&modificationDate=1791917436829&cacheVersion=1&api=v2&width=561&height=326)

Los dos retornos son mutuamente excluyentes: el comprador vuelve a una URL o a la otra, nunca a ambas.

## Paso a paso

### Paso 1: Agregar el botón de pago en el checkout

Creamos un botón "Pagá con MODO" en el checkout de la tienda. Es un botón común que dispara la función de checkout; no requiere ningún atributo ni contenedor especial de MODO.

```
<button onclick="goToCheckout()">Pagá con MODO</button>
```

Los lineamientos de marca para el botón (texto, isologo, colores y tamaños admitidos) están en [merchants.modo.com.ar/docs/a6a11628-1019-46d1-b81f-592bea5d23ac](https://merchants.modo.com.ar/docs/a6a11628-1019-46d1-b81f-592bea5d23ac).

### Paso 2: Generar el payment request desde el backend

Al hacer click en el botón, el frontend llama a un endpoint propio de la tienda con los datos de la compra. Ese endpoint genera el payment request contra los servicios de MODO y devuelve el `id`.

⚠️ **Importante:** el payment request se genera siempre desde el backend de la tienda, no desde el navegador. Las credenciales de integración no deben quedar expuestas en el frontend: el frontend solo recibe el `id` resultante.

### Paso 3: Redirigir al site de pagos de MODO

Con el `id` obtenido, redirigimos al comprador al site de pagos pasando los tres parámetros de redirección por query string.

```
<script>
  async function goToCheckout() {
    // 1. El backend de la tienda genera el payment request contra MODO
    const res = await fetch('https://backend-de-la-tienda.com/api/modo-checkout', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ price: 7000 })
    });

    const { id } = await res.json();

    // 2. URLs propias a las que MODO devolverá al comprador
    const callbackSuccess = 'https://la-tienda.com/pago/exito';
    const callback = 'https://la-tienda.com/pago/error';

    // 3. Redirección al site de pagos de MODO
    const url = new URL('https://site.modo.com.ar/checkout');
    url.searchParams.set('id', id);
    url.searchParams.set('callbackSuccess', callbackSuccess);
    url.searchParams.set('callback', callback);

    window.location.href = url.toString();
  }
</script>
```

### Paso 4: Resolver el retorno del comprador

Al terminar el flujo, MODO redirige al comprador a `callbackSuccess` o a `callback`. Ambas URLs son páginas de la tienda y deben estar implementadas antes de salir a producción.

### Parámetros de redirección

Los tres parámetros se envían por query string en la URL del site de pagos y son **obligatorios**.

****

****

``

``

``

``

| Parámetro | Descripción |
| --- | --- |
| id | Identificador único del payment request devuelto por el backend de MODO. Es de un solo uso: cada intento de pago necesita un id nuevo. |
| callbackSuccess | URL de la tienda a la que MODO redirige cuando el pago se aprueba. Es el punto donde se confirma la compra al comprador (por ej. la página de agradecimiento). |
| callback | URL de la tienda a la que MODO redirige en los casos no exitosos: rechazo, error o abandono del comprador. Desde acá se gestiona el reintento (por ej. la página del checkout). |

### URLs por ambiente

La URL que vamos a configurar dependerá de si estamos en un entorno productivo con credenciales productivas, o en un entorno de preproducción con credenciales de test. La estructura es idéntica en ambos ambientes; solo cambia el dominio.

#### Preproducción:

```
https://site.preprod.modo.com.ar/checkout?id=${paymentRequestId}&callbackSuccess=${callbackSuccess}&callback=${callback}
```

#### Producción:

```
https://site.modo.com.ar/checkout?id=${paymentRequestId}&callbackSuccess=${callbackSuccess}&callback=${callback}
```

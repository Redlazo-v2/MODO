# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Autenticación (token)

- URL: https://merchants.modo.com.ar/docs/ae9bf7c2-01cb-4107-9147-9649882bc5c0
- Título: Autenticación (token)
- Actualizado: 2025-08-26T20:08:07.071Z

Esta API REST proporciona un mecanismo para generar un token de acceso que se utilizará para autenticar las solicitudes a otros endpoints de la API. El token de acceso se requiere para acceder a recursos protegidos y realizar operaciones seguras.

 ⚠️ **Notas:**

- 

El token de acceso tiene una duración de una semana desde su generación.
- 

Se recomienda manejar de manera adecuada el uso del token para evitar generar nuevas solicitudes mientras el token no haya expirado. Se solicita implementar un mecanismo para detectar y manejar las distintas solicitudes con tokens no expirados de manera eficiente.
- 

**Importante:** Conservar y reutilizar el mismo token en múltiples solicitudes en lugar de solicitar un nuevo token para cada request.
- 

Este servicio tiene implementado un **rate limit** que no permite más de 10 pegadas por cada 10 minutos.

## Generar Token de Acceso[​](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#generar-token-de-acceso)

**Endpoint**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#endpoint)

POST {{base_url}}/v2/stores/companies/token

**Parámetros de la solicitud**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#par%C3%A1metros-de-la-solicitud)

****

****

****

****

| Parámetro | Tipo | Requerido | Descripción |
| --- | --- | --- | --- |
| username | string | ✅ | Nombre de usuario |
| password | string | ✅ | Contraseña del usuario |

**Ejemplo de cuerpo de solicitud**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#ejemplo-de-cuerpo-de-solicitud)

```
{
 "username": "example",
 "password": "example"
}
```

**Ejemplo de Solicitud con cURL**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#ejemplo-de-solicitud-con-curl)

A continuación se muestra un ejemplo de cómo realizar una solicitud a la API utilizando cURL:

```
curl -X POST \
 https://merchants.preprod.playdigital.com.ar/v2/stores/companies/token \
 -H 'User-Agent: <Merchant-Name>' \
 -H 'Content-Type: application/json' \
 -D '{
   "username": "example",
   "password": "example"
 }'
```

El valor `<Merchant-Name>` mostrado en los ejemplos es solo un placeholder. Debe reemplazarse por el **nombre real **del comercio. En caso de no enviar este header, la solicitud será rechazada como ya lo explicamos [acá](https://merchants.modo.com.ar/docs/85ff91ff-c7f0-4cca-912b-aea058f0eb98).

**Respuesta Exitosa**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#respuesta-exitosa)

Código de estado: **201** Created

Cuerpo de la respuesta:

```
{
    "access_token": "example",
    "token_type": "Bearer",
    "expires_in": 604800
}
```

**Respuestas de Error:**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/auth#respuestas-de-error)

- 

**400** **Bad Request**: Si faltan parámetros obligatorios o los parámetros son inválidos.
- 

**401** **Unauthorized**: Si las credenciales proporcionadas son incorrectas.
- 

**500** **Internal Server Error**: Si hay un error interno en el servidor.

## Conocer tiempo vencimiento token

Dependiendo de la implementación, es lo que recomendamos.

Si se quiere crear un TTL (Time to Live) en Redis al obtener el token, recomendamos utilizar el valor del campo `expires_in`.

Si se quiere validar si el token está vencido, recomendamos utilizar el valor del campo `exp` que se obtiene desde `access_token`.

El `expires_in` está en segundos.

El `access_token` es un JWT (JSON Web Token).

El `exp` está en Unix Timestamp.

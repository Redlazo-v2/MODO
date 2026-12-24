# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Inicio

- URL: https://merchants.modo.com.ar/docs/85ff91ff-c7f0-4cca-912b-aea058f0eb98
- Título: Inicio
- Actualizado: 2025-08-26T17:14:05.327Z

Nuestra plataforma de integración backend proporciona una solución completa para facilitar los pagos en tu comercio ecommerce. Con nuestra API REST, podés crear fácilmente intenciones de pago para carritos de compras, lo que permite a tus clientes realizar transacciones de manera rápida y segura.

⚠️ **Importante:** nuestra integración no puede ser funcional al tener una VPN activa. 

## **Base URL**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/inicio#base-url)

- 

Preproducción: [https://merchants.preprod.playdigital.com.ar](https://merchants.preprod.playdigital.com.ar/)
- 

Producción: [https://merchants.playdigital.com.ar](https://merchants.playdigital.com.ar/)

Asegúrate de utilizar la URL correspondiente según el entorno en el que estés trabajando.

⚠️ **Nota: **es mandatorio enviar en el header el atributo **User-Agent** con el nombre del comercio en todos los requests que se realizan contra los servicios de MODO, caso contrario la solicitud será rechazada.

## **Recomendaciones**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/backend/inicio#recomendaciones)

Para garantizar una integración óptima y una experiencia de usuario fluida, te recomendamos seguir estas sugerencias:

- 

**Manejo de Errores:** Implementa un manejo adecuado de errores para capturar cualquier problema que pueda surgir durante la integración, como errores de red, errores de validación de datos, etc.
- 

**Pruebas Exhaustivas:** Realiza pruebas exhaustivas en un entorno de preproducción antes de implementar cambios en producción para asegurarse de que todo funcione correctamente y evitar posibles interrupciones del servicio.

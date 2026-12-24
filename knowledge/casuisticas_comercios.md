# Casuísticas de comercios MODO

Fuente interna: `comercios.tsv`

## 1. Testing y Preproducción

### Acceso a App Tester (MODO Stage)

**Consulta:** Error "Esta app ya tiene la cantidad máxima de verificadores" al intentar instalar la APK de pruebas MODO Stage desde la invitación pública.

**Solución frecuente:** Solicitar invitación directa por correo como verificador a integraciones-online@modo.com.ar o usar el formulario de credenciales de testing.

### Error de QR Inválido en Preproducción

**Consulta:** La app MODO Stage muestra el mensaje "Este código QR no es válido para pagar" al escanear QR generados en ambiente de pruebas.

**Solución frecuente:** Verificar que el processor_code de preproducción esté habilitado con el gateway (Payway/Decidir) y asegurar el uso de la APK de Stage con tarjetas de prueba.

### Solicitud de Credenciales de Testing Propias

**Consulta:** Solicitud de credenciales propias de preproducción para hacer pruebas end-to-end con URL de webhook propia.

**Solución frecuente:** Completar el formulario oficial "Solicitud de Credenciales MODO testing".

## 2. Integración y Plugins

### Incompatibilidad con Plugins Legacy (WooCommerce v1)

**Consulta:** El plugin "Paga con MODO" (v1.1.0) solicita Client ID / Client Secret / Store ID y falla la autenticación al ingresar credenciales v2 (Username / Password / Processor Code).

**Solución frecuente:** Desinstalar el plugin v1 no actualizado y migrar a la integración nativa por SDK v2 o utilizar integradores/pasarelas compatibles como Mobbex.

### Errores HTTP 500 / 403 al Crear Payment Request

**Consulta:** Falla en la creación del payment_request (HTTP 500 Internal Server Error o 403 Forbidden de adquirentes) tras autenticarse correctamente.

**Solución frecuente:** Revisar en el portal del gateway (Payway/Decidir/Getnet) que las API Keys públicas/privadas y Site ID de producción/sandbox estén correctamente configuradas y con permisos de cobro online.

### Validación de Montos Mínimos

**Consulta:** Rechazo o fallo en la creación de payment-requests al enviar montos por debajo del umbral mínimo del gateway.

**Solución frecuente:** Respetar los montos mínimos de procesamiento documentados por gateway (ej. $30 ARS para Decidir / Decidir+).

## 3. Modelos Multi-Comercio y Agregadores

### Modelo de Plataforma / Partner vs Merchant Individual

**Consulta:** Consultas sobre si una plataforma puede operar con múltiples vendedores bajo una única credencial o realizar altas masivas/por API.

**Solución frecuente:** Cada razón social (CUIT) constituye un merchant independiente y requiere su propio set de credenciales MODO mediante el formulario de alta (48-72h hábiles).

### Split de Pagos (Pagos Distribuidos)

**Consulta:** Necesidad de dividir los fondos de una transacción entre la plataforma principal y sub-comercios o vendedores.

**Solución frecuente:** Utilizar el parámetro sub_payments disponible en integraciones con Decidir 2.0/Tradicional o Line Payments.

## 4. Especificaciones API v2 y Webhooks

### Firma JWS y Seguridad de Webhooks

**Consulta:** Consultas sobre el algoritmo de firma de webhooks (RS256), timestamp y rotación de claves públicas (JWKS).

**Solución frecuente:** La firma utiliza el algoritmo RS256. Se recomienda refrescar el JWKS con cadencia defensiva (ej. semanal) y validar la unicidad del ID de intención para evitar ataques de Replay.

### Idempotencia y Manejo de Errores 422

**Consulta:** Respuesta HTTP 422 al reenviar una creación con un external_intention_id ya utilizado.

**Solución frecuente:** El error 422 garantiza que no se creó un segundo pago. El comercio debe guardar la relación external_intention_id -> MODO ID al recibir el HTTP 201 inicial.

### Expiración, Estado y Cancelación de Intenciones

**Consulta:** Consultas sobre endpoint de cancelación (403 RBAC), tiempo de expiración (expiration_date) y consulta de estados (/v2/payment-requests/{id}/data).

**Solución frecuente:** La cancelación se gestiona por expiración (5 a 10 min). El estado final se consulta en el endpoint /data y los estados intermedios se reciben por Webhook.

## 5. Medios de Pago y Condiciones Comerciales

### Planes de Cuotas y Códigos comerciales (cc_code)

**Consulta:** Configuración de cuotas (1CSI, 3CSI, 6CSI, 3CCI, etc.) al generar payment requests.

**Solución frecuente:** Se definen libremente en el request enviando el cc_code correspondiente según la tabla de condiciones comerciales acordada con el gateway.

### Dinero en Cuenta / PCT en Botón de Pago

**Consulta:** Consultas sobre aceptación de Pagos con Transferencia / Saldo en Cuenta desde el Botón de Pago v2.

**Solución frecuente:** El Botón de Pago v2 opera exclusivamente con tarjetas de crédito y débito. Pagos con Transferencia (PCT / Dinero en cuenta) corresponde al producto MODO Conexiones.

### Uso Presencial o Híbrido del Botón de Pago

**Consulta:** Intentos de utilizar el Botón de Pago e-commerce en pantallas de caja, tótems o menús digitales de mesa.

**Solución frecuente:** El Botón de Pago está diseñado para flujo e-commerce. Para cobro presencial en caja/POS se debe derivar a la línea de producto de comercios físicos / POS integrado.

### Adhesión a Promociones Bancarias

**Consulta:** Pasos requeridos para que las promociones bancarias apliquen a las ventas realizadas con Botón de Pago.

**Solución frecuente:** El comercio debe adherirse con el banco emisor compartiendo el Site ID registrado en el gateway de pagos.

# Casuísticas de integraciones online MODO

Fuente interna: `integraciones_online.tsv`

## 1. Onboarding y Credenciales Técnicas

### Modelo de Plataforma sin OAuth 2.0 (1 Merchant = 1 Integración)

**Consulta:** No existe flujo OAuth 2.0 ni alta como plataforma; cada razón social (CUIT) tiene sus credenciales y si opera vía ERP/plataforma, el comercio las comparte bajo su resguardo.

**Solución frecuente:** Cada comercio gestiona sus credenciales individuales y las comparte con la plataforma para que genere el payment-request en su nombre.

### Rotación y Discontinuación de Credenciales Genéricas de Preprod

**Consulta:** Las credenciales genéricas de preproducción dejaron de funcionar (401); además, no hay self-service para rotar o revocar credenciales productivas.

**Solución frecuente:** Solicitar credenciales de test propias por formulario; la rotación o revocación de credenciales se gestiona vía soporte de MODO (link 1Password de un solo uso).

### Alta en IPG (Fiserv) y Formularios Separados (Crédito/Débito vs PCT)

**Consulta:** Dudas sobre gestión de Store ID (13 dígitos, inicia en 59) en Fiserv y requisitos distintos para Crédito/Débito vs PCT (MCC, subcódigo, token), sin poder mezclar credenciales preprod/prod.

**Solución frecuente:** Solicitar alta en IPG habilitado para nodo MODO en Fiserv y completar formularios productivos separados para Crédito/Débito y PCT.

### Acceso a MODO Stage (Límite de Verificadores) y Homologación

**Consulta:** Error "Esta app ya tiene la cantidad máxima de verificadores" al instalar MODO Stage y consultas sobre requisitos formales de certificación antes de producción.

**Solución frecuente:** Pedir invitación directa por correo como tester a integraciones-online@modo.com.ar y completar validación end-to-end en preproducción antes de salir a producción.

## 2. Frontend y UX del SDK v2

### Path Mandatorio: Site de Pagos por Redirección vs Integración Nativa

**Consulta:** Comercios intentando implementar QR nativo o modal antiguo (bundle.js), modelos que ya no se habilitan para nuevos go-lives.

**Solución frecuente:** Migrar el frontend a redirección hacia el Site de Pagos hospedado por MODO (`site.modo.com.ar/checkout`) manteniendo el backend de API v2.

### Eliminación de Reintentos Automáticos en Site de Pagos

**Consulta:** Al migrar del modal al Site de Pagos, los reintentos automáticos fueron eliminados y el usuario vuelve al `callback` no exitoso tras error o abandono.

**Solución frecuente:** Implementar reintento manual en el e-commerce: ante retorno a `callback`, generar un nuevo payment-request (nuevo `id`) y redirigir nuevamente.

### QR con `fake-token` y `deeplink` sin Identificador en Producción

**Consulta:** La respuesta de `/v2/payment-requests/` devuelve `fake-token` en el subcampo 01 de EMVCo 26 y el `deeplink` llega sin ID (`modo.com.ar/pagar/`).

**Solución frecuente:** Verificar con Payway/MODO la habilitación completa del Site ID y `processor_code` en producción antes de activar el botón en tienda.

## 3. Requisitos Backend y API v2

### Longitud Máxima de `external_intention_id` (`site_transaction_id`)

**Consulta:** La pasarela rechaza con `invalid_request_error | invalid_param: site_transaction_id` cuando `external_intention_id` supera 40 caracteres (ej. `<pedido>-<UUID>` de 42 chars).

**Solución frecuente:** Limitar `external_intention_id` a máximo 40 caracteres (ej. enviar solo UUID de 36 chars), manteniendo unicidad por request (duplicado devuelve 4xx/422).

### Error HTTP 500 en Producción por Configuración de Gateway

**Consulta:** Obtención exitosa de token pero HTTP 500 "Internal server error" al crear payment-requests en producción con Payway (Decidir Plus).

**Solución frecuente:** Validar internamente con MODO/Payway que el `processor_code` tenga cargadas las API Keys pública/privada y Template ID de producción del Site ID (no sandbox).

### Reutilización de Token (7 Días) y Rate Limits

**Consulta:** Consultas sobre si los límites de 10 tokens/10 min y 600 consultas/10 min aplican por IP o por comercio.

**Solución frecuente:** Cachear y reutilizar el token de auth durante su vigencia de 7 días para evitar alcanzar el límite de 10/10 min en el endpoint de token.

### Rechazos `DENIED` en Testing por Montos Altos / Motor de Riesgo

**Consulta:** Todas las tarjetas de prueba en MODO Stage resultan rechazadas (`DENIED`) al testear con montos altos en ambiente de preproducción.

**Solución frecuente:** Realizar pruebas en testing con montos bajos (ej. $1.000 ARS) y `cc_code: 1CSI` para evitar reglas restrictivas del motor de riesgo.

## 4. Webhooks y Seguridad

### Webhook Único Centralizado, Firma JWS (RS256) y JWKS

**Consulta:** Dudas sobre uso de URL única de plataforma en `webhook_notification`, algoritmo de firma (no informado en JWKS) y validación de URLs en staging con contraseña.

**Solución frecuente:** Usar `webhook_notification` centralizado mapeando por `id` y `external_intention_id`; verificar firma JWS con `RS256` refrescando `.well-known/jwks.json` periódicamente.

### Estados Finales (`ACCEPTED`), Expiración (`REJECTED`) y QR Vencido

**Consulta:** Discrepancia documental entre `APPROVED` y `ACCEPTED`, comportamiento al vencer `expiration_date` (sin zona horaria) y escaneo de QR expirado.

**Solución frecuente:** El estado final correcto es `ACCEPTED`; al vencer queda en `REJECTED` (sin webhook específico de vencimiento) y un QR vencido redirige al callback de rechazo.

## 5. Condiciones Comerciales y Devoluciones

### Devoluciones (Refunds) Sincrónicas e Idempotencia por Saldo

**Consulta:** Consultas sobre ausencia de webhook de devolución, clave de idempotencia en refunds y devoluciones parciales con cuenta bancaria.

**Solución frecuente:** `POST /v2/payment-requests/{id}/refund` responde sincrónicamente (201/error) sin webhook ni clave de idempotencia (depende del saldo remanente; cuenta bancaria en Payway solo admite devolución total).

### Submerchants, `Financing Online ID` y Exclusividad Bancaria

**Consulta:** Alta de submerchants en agregadores y configuración de preventas exclusivas por banco (ej. BINs Banco Macro) sin concatenar campos en el payment-request.

**Solución frecuente:** Enviar `processor_code` y `cc_code` separados en el request; el banco carga la promo sobre el `Financing Online ID` (`processor_code.cc_code`) y los eventos exclusivos usan filtro de banco/BINs.

### No Extensibilidad de Promos POS a Online y QR Presencial

**Consulta:** Expectativa de que promos bancarias del POS físico apliquen al e-commerce y consultas sobre cobro QR presencial desde software de gestión/POS.

**Solución frecuente:** Las promos online requieren adhesión bancaria separada informando el Site ID del gateway; el cobro QR presencial se canaliza vía adquirentes (Payway/Fiserv) o squad presencial.

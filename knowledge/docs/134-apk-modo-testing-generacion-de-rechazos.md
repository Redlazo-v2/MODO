# apk MODO Testing / Generación de rechazos

- URL: https://merchants.modo.com.ar/docs/9bf9d946-77ce-4dfc-ad47-1ba0d75a76b4
- Título: Generación de rechazos
- Actualizado: 2025-05-12T14:36:42.432Z

## Contexto

Es posible realizar las pruebas de los posibles casos de error que pueden llegar a presentarse en producción, para esto se propone un mock a través sobre los montos que habilitan a que la transaccioón quede rechazada por el motivo que se quiera probar.

## Desarrollo de la solución

**¿Cómo reproducir errores de pagos con QR?**
Con el fin de abarcar todas las razones por las cuales el pago podría quedar rechazado, se propone el mock de pruebas desde el ambiente de **preproducción** de MODO.

Según el error que quieren reproducir y obtener los resultados en sus pruebas se debe generar la intención de pago con el monto indicado en la siguiente tabla.

****

****

****

| Operation_error | Monto | Detalle |
| --- | --- | --- |
| SECURITY_CODE_ERROR | 25.55 | El código de seguridad que ingreso de su tarjeta es incorrecto. Por favor vuelva a ingresarlo en "billetera" o elimine la tarjeta y vuelva a cargarla de manera correcta. |
| DENIED_INVALID_INSTALLMENTS | 25.56 | La cantidad de cuotas seleccionada es inválida. Intente nuevamente con otro plan de cuotas. |
| DENIED_UNAVAILABLE_INSTALLMENTS | 25.57 | No opera en cuotas. La cantidad de cuotas seleccionada es inválida. Intente nuevamente en una sola cuota. |
| DENIED_OFFLINE_ISSUER | 25.58 | Hubo un problema al comunicarse con el banco emisor para autorizar la transacción. El cliente debe intentar procesar esta transacción nuevamente. Si el problema persiste, el titular de la tarjeta debe comunicarse con su banco. o intente con otro medio de pago. |
| DENIED_RETAIN_CARD | 25.59 | El banco emisor rechaza la transacción ya que se sospecha que existe un fraude en este número de tarjeta de crédito. El pago ha sido rechazado. Reintente con otro medio de pago. Supervise las transacciones posteriores para verificar si hay transacciones fraudulentas en tarjetas alternativas. Si hay varias transacciones fraudulentas, comuníquese con nosotros. |
| DENIED_SYSTEM_ERROR | 25.6 | Hubo un error en el sistema del adquirente al procesar el pago, por favor reintente de nuevo. |
| DENIED | 25.61 | El pago ha sido rechazado. Reintente con otro medio de pago. Este tipo de rechazos frecuentemente suceden porque la operación no pasa alguna de las reglas del motor de riesgo. |
| DENIED_05 | 25.90 | El pago ha sido rechazado. Comunícate con tu banco o reintente con otro medio de pago. Este tipo de rechazos suceden porque la operación no pasa alguna de las reglas del motor de riesgo y no se soluciona reintentando el pago con el mismo método de pago. |
| DISABLED_CARD | 25.62 | La tarjeta de crédito que está utilizando no está habilitada. Llame para habilitarla e intente nuevamente, o utilice otro medio de pago. |
| EXPIRED_CARD | 25.63 | La tarjeta de crédito que está utilizando está vencida. Reintente con otro medio de pago. |
| INSUFFICIENT_FUNDS | 25.64 | No fue posible procesar su pago por fondos insuficientes en este momento. Intente nuevamente más tarde. |
| INVALID_AMOUNT | 25.65 | No fue posible procesar su pago en este momento. Intente nuevamente más tarde. |
| INVALID_CARD_EXPIRATION_DATE | 25.66 | Detectamos un error en la fecha de vencimiento que ingreso en su tarjeta, por favor borrela y vuelva a ingresala correctamente. |
| INVALID_CARD | 25.67 | Alguno de los datos ingresados no es correcto. Revíselos e intente nuevamente, o pruebe con otro medio de pago. |
| INVALID_MERCHANT | 25.68 | Este error indica que los detalles ingresados son incorrectos o que su establecimiento comercial no funciona. |
| LIMIT_EXCEEDED | 25.69 | Ha excedido el límite de su tarjeta. Intente con otro medio de pago. |
| MAX_INSTALLMENTS_EXCEEDED | 25.7 | La cantidad de cuotas seleccionada es inválida. Intente nuevamente con otro plan de cuotas. |
| NOT_CURRENT_CARD | 25.71 | Su tarjeta aún no se encuentra vigente. Reintente con otro medio de pago. |
| PENDING_AUTHORIZATION | 25.72 | Esta operación requiere autorización. Llame al número que figura en el dorso de su tarjeta para autorizar el pago, e intente nuevamente. |
| TRANSACTION_ERROR | 25.74 | El usuario eligió pagar con una determinada cantidad de cuotas proveniente de una promoción que no fue correctamente vinculada al storeId con el que se generó la intención de pago. |

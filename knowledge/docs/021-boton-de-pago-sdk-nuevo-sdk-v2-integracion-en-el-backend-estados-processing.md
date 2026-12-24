# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Estados / Processing

- URL: https://merchants.modo.com.ar/docs/9e8fab98-7760-4790-bd51-208f2e4e45ac
- Título: Processing
- Actualizado: 2025-06-13T14:08:19.024Z

El estado **Processing** indica que la plataforma está actualmente procesando la transacción de pago después de que el usuario ha confirmado realizar el pago. Durante esta fase, se llevan a cabo las validaciones necesarias y se realiza la transacción.

**Ejemplo de implementación**

```
{
  "id": "f15c5daf-a91e-4ec2-a2fd-86d656c82f4c",
  "status": "PROCESSING",
  "external_intention_id": "7e321949-e339-4800-ae00-bd0e2db86b47",
  "message": "example.message",
  "signature": {
    "payload": "example.payload",
    "protected": "example.protected",
    "signature": "example.signature"
  }
}
```

**Detalle**[**​**](https://merchants.modo.com.ar/docs/boton-de-pago/webhook/scanned#detalle)

- 

**id**: Es el ID de la payment request.
- 

**status**: Es el estado actual de la payment request, en este caso indicando el escaneo del mismo.
- 

**external_intention_id**: Es el ID que se envía al crear la payment request con la propiedad **external_intention_id**.
- 

**message**: Este puede ser cualquier mensaje de tipo string que envíe el e-commerce al momento de crear la payment request.
- 

**signature**: Objeto que permite verificar la firma del payload y confirmar que fue enviado por MODO.

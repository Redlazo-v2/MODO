# Botón de Pago (sdk) / Nuevo SDK v2 / Integración en el Backend / Estados / Scanned

- URL: https://merchants.modo.com.ar/docs/bc18ce42-0a1e-463a-8550-9f32983ffa2c
- Título: Scanned
- Actualizado: 2025-06-13T14:08:11.757Z

El estado **Scanned** indica que el código QR ha sido escaneado, o se ha abierto la app MODO o bancaria mediante el deep link asociado al pago. En este punto, el usuario se encuentra en la selección de tarjetas y seleccionando el plan de financiación.

**Ejemplo de implementación**

```
{
  "id": "f15c5daf-a91e-4ec2-a2fd-86d656c82f4c",
  "status": "SCANNED",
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

# Plugins / VTEX / Información de la Transacción / Visualizar la información de la transacción

- URL: https://merchants.modo.com.ar/docs/eb13664c-f37a-44c4-a04a-9f9ac21f7c0a
- Título: Visualizar la información de la transacción
- Actualizado: 2025-09-24T17:38:47.227Z

MODO opera como billetera en VTEX, lo que significa que la información de la transacción, se genera con el postpago.

Para poder obtener la información como los datos del medio de pago y usuario, tenés que:

1. 

Ingresar al Admin de VTEX 
1. 

Abrir la sección de **Pedidos** en el menú de la izquierda y luego seleccionar la opción **Transacciones**
1. 

Ingresar una transacción
1. 

Dentro de una transacción, vas a encontrar la sección llamada **EVENTOS DE LA TRANSACCIÓN** (logs de la operación)

![imagen](https://lh7-rt.googleusercontent.com/docsz/AD_4nXecEYtOAdrBQH5YPD_O1Covq816M7UYJaYjk9MNNIs2euOlFsX89rv6jgJ82_-gFvos0fQ86aw30BV5V74sgpCFJW9OVm2KB1iimfiwn0MUeFPjJKMBFPwxCatTnnLLu3st1hr-jQ?key=7o2uvG_xADdvDvnZ64YZqgTg)

1. 

En el evento llamado ***modopartnerar-connector-modo-v0 Callback*** encontrarás el campo **message**, con el detalle de la transacción y toda la información correspondiente. 

⚠️  **Nota:** te dejamos[ acá](https://merchants.modo.com.ar/docs/1dd1e5fc-b923-481e-b1d9-7d82f8ba4b00) la explicación de cada campo

 

### **Ejemplo transacción con pago aprobado**
![imagen](https://lh7-rt.googleusercontent.com/docsz/AD_4nXd9Q-t_0NXVcAzXfMSYmQJR3onTegKvYOXDN052Wg_hhF7vr2e22upv0CQ3qd9Kpn9DWoJzPTSb3hQGafQm_El5rUAxQ1u4DTYwUmLHi8BGdtKCGGqNmGzIZWigO8270lL1X9NX2A?key=7o2uvG_xADdvDvnZ64YZqgTg)

### **Ejemplo transacción con devolución total**

En este caso, al ser una devolución total, también se cancela la transacción.
![imagen](https://lh7-rt.googleusercontent.com/docsz/AD_4nXe6QZctW8BC1w4FeZt32zfx9sN8rkxP7qJA1vLBUY3y3qdgObaYUsfAQbs32hGCArM-ANfhHIxVpoOWXiFb37ioLV-DHKiKBJzDby_qfb8xzO8MJ3DObbTmPK-I_Tfw_M41SPH4cA?key=7o2uvG_xADdvDvnZ64YZqgTg)

Para confirmar que la devolución total se ejecutó de forma correcta, dentro del evento **modopartnerar-connector-modo-v0**  deberíamos ver la confirmación de la cancelación **“Cancellation response received: [200 OK]”** 
![imagen](https://lh7-rt.googleusercontent.com/docsz/AD_4nXdnwEC9QFe4Wujsp8in105BC-taF_YzSc3-hNfBMwjMeZ6NuRfYUteFBdhZMctwGKk9_GJHf5qzrFAdwGrWLStq_zHMqL8oRbcpH8VjOIYR37tLqAFoJZHrhrVhdCpYT2PxSHZXnw?key=7o2uvG_xADdvDvnZ64YZqgTg)

### **Ejemplo transacción con devolución parcial**

En este caso, al ser una devolución parcial, no se cancela la transacción.

Para confirmar que la devolución parcial se ejecutó de forma correcta, dentro del evento **modopartnerar-connector-modo-v0** deberíamos ver la confirmación de la cancelación **“Refund response received: [200 OK]”**
![imagen](https://lh7-rt.googleusercontent.com/docsz/AD_4nXc4ATZuNtwUrHLwx2nM96GraEfaaih1Eh4W3r0-_FkI8TBbeuudavpOX1mqJj6U1cV4JRnclc2HzMuHz1X38soi9saZ1Z4nF3sNnpO-zJNGf5pItfRpZlSZykcTi7E-b_g4OxKwJA?key=7o2uvG_xADdvDvnZ64YZqgTg)

Ahora bien, puede que la misma no se haya ejecutada de forma satisfactoria. De ser así, nos daríamos cuenta ya que dentro del evento **modopartnerar-connector-modo-v0** veríamos **“Refund response received: [500 InternalServerError]”**
![imagen](https://lh7-rt.googleusercontent.com/docsz/AD_4nXc6bJ8b0hADL6lrjgAhomyqEqCGkrmyHUrq91Kj4vdrGy1B17bXQYmiS_loO2WSyyyJLF8CY8DuAYN235FUA0mzoS11ifKtaiC0pwjNEtjvTG_MH4zEc3_PCzalFcRIW3q0E-AAwg?key=7o2uvG_xADdvDvnZ64YZqgTg)

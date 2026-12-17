# Informe Técnico del Sistema de Control de Consumo de Agua – OTB Miraflores

**Autor y desarrollador:** Ing. Sergio Rodrigo Cardenas Rivera, vecino de la OTB Miraflores.

## 1. Antecedentes

Durante todo el tiempo que los vecinos han controlado el consumo de agua de la OTB Miraflores, se han presentado dificultades en el manejo de la información, tanto en los registros de consumo de cada socio como en los pagos correspondientes. Esta información incrementa en volumen cada gestión que pasa, haciendo más tardío y complicado su control.

Por esta razón se plantea el desarrollo de un Sistema Informático que ayude a controlar de manera precisa el registro y el cobro del consumo de agua de los vecinos de la OTB Miraflores.

## 2. Descripción General del Sistema

El sistema desarrollado permite la gestión de la información y de los cobros sobre el consumo de agua de todos los medidores de la OTB Miraflores. Sus principales funciones son:

- Registro de **vecinos (socios)** y de sus **medidores**.
- Registro de **lecturaciones** por bimestre.
- **Cálculo automático** del consumo y de la deuda de cada vecino.
- Registro de **cobros** y emisión de **recibos** en PDF e impresos.
- Registro de **ingresos y egresos** de caja.
- Generación de **reportes** de deudores, consumo y pagos.
- Registro de **cada acción** realizada en el sistema bajo el nombre del usuario que ingresó.

## 3. Tipos de Usuario y Permisos

El sistema permite el acceso a todos los socios de la OTB, con diferentes permisos según el tipo de usuario.

### 3.1. Administrador

- **Gestión de vecinos:** crear, habilitar, deshabilitar y editar los datos de los socios.
- **Gestión de medidores:** crear, habilitar, deshabilitar y editar los datos de los medidores de los socios.
- **Gestión de lecturaciones:** creación, modificación y registro de lecturaciones por bimestre para cada socio de la OTB.
- **Gestión de cobros:** registro y cancelación de cobros por consumo de agua de cada socio.
- **Generación de reportes:** lista general de deudores, consumo por vecino y por gestión, y pagos por rango de fechas.

### 3.2. Cobrador

- Registro de lecturaciones por bimestre para cada socio de la OTB.
- Cobro de las deudas asociadas a un socio, por cada medidor que posea.

### 3.3. Vecino

- Visualización de las deudas y del consumo de cada medidor que pertenezca al socio.

## 4. Requerimientos Funcionales

1. Los usuarios podrán consultar desde cualquier dispositivo sus cuentas pendientes y realizadas.
2. El encargado de lecturación podrá subir al sistema las lecturas hechas manualmente, para que el sistema realice los cálculos y determine la deuda del vecino.
3. El encargado del cobro podrá cobrar la deuda del vecino, registrando el pago y emitiendo un recibo electrónico en PDF y un recibo físico impreso con los detalles del pago.
4. El encargado de caja podrá registrar los ingresos y egresos que se tienen en la caja de la OTB.

## 5. Requerimientos No Funcionales

### 5.1. Gestión de usuarios y seguridad

El sistema cuenta con gestión de usuarios, con acceso mediante usuario y contraseña. Permite:

- Ingresar y salir del sistema.
- Registrar toda acción dentro del sistema bajo el nombre del usuario que ingresó.

> **[ESPACIO PARA CAPTURA DE PANTALLA: Pantalla de inicio de sesión]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

### 5.2. Interfaz

- Panel de navegación lateral, orientado a pantallas panorámicas o de escritorio.
- Acceso desde cualquier dispositivo con conexión a internet.

### 5.3. Disponibilidad, durabilidad y seguridad de los datos

El sistema se ha diseñado para perdurar en el tiempo, ser de fácil acceso, ser seguro ante posibles catástrofes que pongan en peligro la integridad de los datos y ser compatible con cambios y actualizaciones futuras de la tecnología y del entorno.

## 6. Módulo de Vecinos y Medidores

- Acceso a los datos de cada vecino mediante una grilla o tabla, ordenada alfabéticamente por apellidos.
- Ficha de cada vecino con acceso a los detalles de su consumo de agua: medidores y pagos.
- Creación de nuevos vecinos (afiliados).
- Creación, habilitación y deshabilitación de los medidores pertenecientes a un vecino.

> **[ESPACIO PARA CAPTURA DE PANTALLA: Grilla de vecinos]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

> **[ESPACIO PARA CAPTURA DE PANTALLA: Formulario de creación o edición de vecino]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

## 7. Módulo de Lecturaciones

Cada bimestre se registran las lecturas de los medidores. El encargado de lecturación sube al sistema las lecturas realizadas manualmente, y el sistema:

1. Calcula el consumo en m³ (lectura actual menos lectura anterior).
2. Determina el monto a pagar según el consumo.
3. Registra la deuda del vecino.

> **[ESPACIO PARA CAPTURA DE PANTALLA: Pantalla de lecturaciones del bimestre]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

## 8. Módulo de Cobros y Recibos

- Consulta de las deudas pendientes del vecino, por cada medidor.
- Registro del pago de la deuda.
- Emisión de un recibo electrónico en PDF y de un recibo físico impreso, con los detalles del pago.
- Registro de ingresos y egresos de la caja de la OTB.

> **[ESPACIO PARA CAPTURA DE PANTALLA: Registro de un cobro]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

> **[ESPACIO PARA CAPTURA DE PANTALLA: Recibo de pago en PDF]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

## 9. Visualización del Consumo y las Deudas

### 9.1. Consumo de agua

- Gráfico lineal del consumo de agua del vecino por gestión.
- Total de consumo en m³ por año.
- Posibilidad de quitar el saldo adeudado del medidor en el gráfico.
- Lista desplegable para seleccionar la gestión que se desea visualizar.

> **[ESPACIO PARA CAPTURA DE PANTALLA: Gráfico de consumo por gestión]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

### 9.2. Detalle de deudas activas y pagadas

- Lista o grilla de deudas activas.
- Total del monto adeudado.
- Lista o grilla de deudas pagadas.

> **[ESPACIO PARA CAPTURA DE PANTALLA: Deudas activas y pagadas]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

## 10. Reportes

- Lista general de deudores.
- Consumo por vecino y por gestión.
- Pagos por rango de fechas.

> **[ESPACIO PARA CAPTURA DE PANTALLA: Ejemplo de reporte]**
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;
>
> &nbsp;

## 11. Descripción Técnica

El sistema está desarrollado con tecnologías vigentes, acorde a las necesidades del sistema, y permite el acceso a sus usuarios desde cualquier dispositivo con acceso a internet. Se desarrolló con las siguientes tecnologías:

| Componente | Tecnología | Servicio de despliegue |
|---|---|---|
| Frontend (interfaz de usuario) | React (v. 19) | Vercel |
| Backend (lógica del sistema) | FastAPI | Render |
| Base de datos | PostgreSQL | Supabase |

## 12. Costo de Mantenimiento

El costo de mantenimiento mensual para que el sistema esté disponible las 24 horas, los 7 días de la semana, es de **Bs. 0**, debido a que se utilizan servicios de software que ofrecen una cuota de uso gratuita, orientada a sistemas que no poseen mucho tráfico de datos.

## 13. Capacitación

Se realizará una **capacitación a las personas encargadas del cobro del agua**, que incluirá:

- Ingreso y salida del sistema.
- Registro de lecturas de los medidores.
- Cobro de deudas y emisión de recibos.
- Consulta de la información de los vecinos y de los reportes.

## 14. Costo de Desarrollo

Tras detallar las capacidades del sistema, sus alcances, limitaciones, y los requerimientos funcionales y no funcionales, se fija el costo de desarrollo del sistema en:

| Concepto | Monto |
|---|---|
| Desarrollo del Sistema de Control de Consumo de Agua – OTB Miraflores | **Bs. 3.500** (tres mil quinientos bolivianos) |

## 15. Conclusiones

El sistema permite a la directiva y a los cobradores de la OTB Miraflores llevar un control preciso del consumo y de los cobros de agua, reduce los errores de cálculo, da transparencia a los vecinos sobre su consumo y sus pagos, y resguarda la información de la OTB para las gestiones futuras, sin costo de mantenimiento mensual.

El desarrollo del sistema y la autoría del presente informe corresponden al **Ing. Sergio Rodrigo Cardenas Rivera**, vecino de la OTB Miraflores.

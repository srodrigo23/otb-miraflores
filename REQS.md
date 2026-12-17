# Requerimientos del Sistema de Gestión del Servicio de Agua — OTB Miraflores

**Versión:** 1.0 · **Fecha:** 1 de noviembre de 2026

---

## 1. Introducción

### 1.1 Propósito del documento
Este documento describe qué hace el sistema (requerimientos funcionales) y bajo qué condiciones de calidad debe hacerlo (requerimientos no funcionales). Sirve como respaldo de lo acordado y como referencia para la directiva de la OTB y los usuarios del sistema.

### 1.2 Propósito del sistema
La OTB Miraflores administra el servicio de agua de su barrio. El sistema reemplaza el registro manual y permite:

- llevar el padrón de vecinos y sus medidores de agua,
- registrar cada bimestre la lectura de todos los medidores,
- calcular automáticamente cuánto debe pagar cada vecino según su consumo,
- registrar los pagos, entregar recibos y consultar quién está al día y quién tiene deudas.

### 1.3 Alcance
El sistema cubre el ciclo completo del cobro por consumo de agua: desde la lectura del medidor hasta el recibo de pago. Otras actividades de la OTB (reuniones, control de asistencia, multas y aportes extraordinarios) no forman parte de esta versión (ver sección 8).

---

## 2. Usuarios del sistema

| Usuario | Descripción | Cómo accede |
|---|---|---|
| **Administrador** | Miembro de la directiva encargado del sistema. Puede registrar y modificar vecinos, medidores, mediciones y pagos. | Con usuario y contraseña. |
| **Cobrador / Lecturador** | Persona que recorre el barrio leyendo los medidores y cobra a los vecinos. | Con usuario y contraseña. |
| **Vecino** | Usuario del servicio de agua. No necesita cuenta. | Solo puede ver su recibo escaneando el código QR impreso en él. |

---

## 3. Estructura general del sistema

![Estructura general del sistema](docs/estructura-sistema.svg)

El sistema tiene cuatro partes:

1. **Aplicación web:** las pantallas que usan el administrador y el cobrador. Se abre desde el navegador de una computadora o de un celular, sin instalar nada.
2. **Servidor:** aplica las reglas del servicio. Verifica quién ingresa, calcula consumos y montos, y registra pagos.
3. **Base de datos:** guarda de forma permanente toda la información (vecinos, medidores, lecturas, deudas y pagos).
4. **Documentos impresos:** planillas, recibos y reportes que el sistema genera en PDF listos para imprimir.

---

## 4. Conceptos clave

| Término | Significado |
|---|---|
| **Gestión** | Año al que corresponde una medición o una deuda (por ejemplo, gestión 2026). |
| **Bimestre** | Periodo de dos meses. Cada gestión tiene seis: Enero‑Febrero, Marzo‑Abril, Mayo‑Junio, Julio‑Agosto, Septiembre‑Octubre y Noviembre‑Diciembre. |
| **Sección** | Zona del barrio (A, B, C, D, E o F). Cada medidor pertenece a una sección. |
| **Código de medidor** | Identificación única del medidor: letra de la sección y número (por ejemplo, **A‑007**). |
| **Medición** | La campaña de lectura de un bimestre. Agrupa la lectura de todos los medidores de ese periodo. |
| **Lectura** | El número que marca un medidor en una medición. |
| **Consumo** | Metros cúbicos (m³) usados en el bimestre: lectura actual menos lectura anterior. |
| **Deuda** | Monto que un vecino debe por el consumo de un medidor en un bimestre. |
| **Recibo** | Comprobante de pago con número correlativo y código QR. |

---

## 5. Requerimientos funcionales

Describen **lo que el sistema hace**.

### 5.1 Ingreso al sistema

| ID | Requerimiento | Descripción |
|---|---|---|
| RF‑01 | Iniciar sesión | El administrador y el cobrador ingresan con su usuario y contraseña. |
| RF‑02 | Mantener la sesión | Al volver a abrir el sistema dentro del tiempo permitido, el usuario sigue conectado sin volver a escribir su contraseña. |
| RF‑03 | Cerrar sesión | El usuario puede salir del sistema en cualquier momento. |
| RF‑04 | Permisos por tipo de usuario | Algunas acciones (por ejemplo, registrar o eliminar vecinos) están reservadas al administrador. |

### 5.2 Vecinos

| ID | Requerimiento | Descripción |
|---|---|---|
| RF‑05 | Registrar vecino | Registrar un vecino con nombres, apellidos y, opcionalmente, carnet de identidad, teléfono y correo. Los nombres se guardan en mayúsculas, como en el padrón. |
| RF‑06 | Evitar duplicados | No se permite registrar dos vecinos con el mismo carnet de identidad o el mismo correo. |
| RF‑07 | Buscar vecinos | Buscar en la lista de vecinos por nombre o apellido. |
| RF‑08 | Ver ficha del vecino | Ver los datos del vecino, sus medidores, el historial de consumo de cada medidor (con gráfico), sus deudas y sus pagos. |
| RF‑09 | Editar vecino | Corregir los datos personales de un vecino. |
| RF‑10 | Eliminar vecino | Dar de baja a un vecino del padrón. |

### 5.3 Medidores

| ID | Requerimiento | Descripción |
|---|---|---|
| RF‑11 | Registrar medidor | Asignar un medidor a un vecino indicando su sección y la lectura inicial al momento de instalarlo. Un vecino puede tener más de un medidor. |
| RF‑12 | Sugerir código | Al registrar un medidor, el sistema propone el siguiente código libre de la sección elegida. |
| RF‑13 | Validar código | El sistema rechaza códigos con formato incorrecto, que no coincidan con la sección o que ya estén en uso, e indica el siguiente código disponible. |
| RF‑14 | Habilitar / deshabilitar medidor | Un medidor puede deshabilitarse (por ejemplo, si se retira) sin perder su historial. El código, la sección y la lectura inicial no se modifican, porque de ellos dependen las lecturas y deudas ya registradas. |

### 5.4 Mediciones y lecturas

| ID | Requerimiento | Descripción |
|---|---|---|
| RF‑15 | Crear medición | Crear la medición de un bimestre y gestión, indicando quién realizará la lectura. |
| RF‑16 | Estados de la medición | Cada medición pasa por tres estados: **Creada → En curso → Cerrada**. El sistema muestra cuántas mediciones hay en cada estado. |
| RF‑17 | Preparar las lecturas | Al iniciar una medición, el sistema crea una lectura en blanco para cada medidor registrado, junto con su lectura anterior. |
| RF‑18 | Imprimir planilla de lecturas | Generar una planilla en PDF con la sección, el medidor, el vecino y la lectura anterior, y una columna vacía para anotar la lectura actual en el recorrido. |
| RF‑19 | Registrar lecturas | Ingresar la lectura actual de cada medidor y agregar observaciones. La tabla de lecturas puede filtrarse por sección y ordenarse. |
| RF‑20 | Cerrar medición | Una medición cerrada ya no admite cambios en sus lecturas. |
| RF‑21 | Eliminar medición | Eliminar una medición creada por error. También se pueden eliminar las deudas pendientes de una medición sin afectar las ya pagadas. |

### 5.5 Consumo, tarifa y deudas

| ID | Requerimiento | Descripción |
|---|---|---|
| RF‑22 | Calcular consumo | El consumo del bimestre es la lectura actual menos la lectura anterior. Si la lectura actual resulta menor (por cambio o reinicio del medidor), el consumo se toma como cero. |
| RF‑23 | Aplicar la tarifa | Hasta 20 m³ se cobra una tarifa fija de **Bs. 20**. Por encima de 20 m³ se cobra **Bs. 1 por cada m³** consumido. |
| RF‑24 | Generar deudas | Se crea una deuda por cada medidor en cada bimestre, y su monto se actualiza al registrar la lectura. |
| RF‑25 | Anular deuda | Si un medidor no pudo leerse, su deuda se anula en lugar de cobrarse. Queda registrada para control, pero no figura como deuda. Una deuda ya pagada no se puede anular. |
| RF‑26 | Consultar deudas | Ver las deudas pendientes o todas las deudas de un vecino, y las deudas generadas en cada medición. |

### 5.6 Cobros y pagos

| ID | Requerimiento | Descripción |
|---|---|---|
| RF‑27 | Registrar pago | Registrar el pago de una deuda indicando fecha, forma de pago y responsable del cobro. |
| RF‑28 | Monto exacto | Cada deuda se paga completa. El monto lo toma el sistema de la deuda, no se escribe a mano, para que el recibo coincida siempre con lo adeudado. |
| RF‑29 | Evitar errores de cobro | No se puede pagar dos veces la misma deuda, ni pagar una deuda anulada o sin monto. |
| RF‑30 | Número de recibo | Cada pago recibe un número de recibo correlativo, visible antes de confirmar el pago. |
| RF‑31 | Imprimir recibo | Generar el recibo en PDF con los datos del vecino, el medidor, el bimestre, las lecturas, el consumo, el monto y un código QR. |
| RF‑32 | Lista de pagos | Consultar todos los pagos registrados, con filtros por rango de fechas, responsable y búsqueda por vecino, y con totales resumidos. |
| RF‑33 | Reporte de cobros | Generar en PDF el reporte de los cobros filtrados (recibo, medidor, vecino, responsable, monto, fecha, hora y bimestre). |

### 5.7 Consulta pública del recibo

| ID | Requerimiento | Descripción |
|---|---|---|
| RF‑34 | Verificar recibo con QR | Al escanear el código QR del recibo, cualquier persona puede ver ese recibo sin iniciar sesión. |
| RF‑35 | Estado de cuenta del vecino | La consulta del recibo muestra además el resumen del vecino por gestión: cuánto pagó, cuánto tiene pendiente y si está al día. |

---

## 6. Requerimientos no funcionales

Describen **cómo** debe funcionar el sistema: seguridad, facilidad de uso, confiabilidad, etc.

### 6.1 Seguridad y privacidad

| ID | Requerimiento | Descripción |
|---|---|---|
| RNF‑01 | Acceso restringido | Solo los usuarios registrados pueden ver o modificar la información del sistema. La única excepción es la consulta de recibo mediante QR. |
| RNF‑02 | Contraseñas protegidas | Las contraseñas se guardan cifradas. Nadie, ni siquiera el administrador del sistema, puede leerlas. |
| RNF‑03 | Sesión segura | La sesión se guarda de forma protegida en el navegador y vence automáticamente después de un tiempo. |
| RNF‑04 | Recibos no adivinables | El código QR de cada recibo usa una referencia aleatoria y no el número correlativo. Así nadie puede recorrer los recibos de otros vecinos cambiando el número. |
| RNF‑05 | Conexión cifrada | En producción, toda la comunicación entre el navegador y el servidor viaja cifrada (HTTPS). |
| RNF‑06 | Permisos por tipo de usuario | El servidor verifica el tipo de usuario antes de ejecutar acciones reservadas. No basta con ocultar botones en la pantalla. |

### 6.2 Facilidad de uso

| ID | Requerimiento | Descripción |
|---|---|---|
| RNF‑07 | Idioma | Todas las pantallas, mensajes y documentos están en español. |
| RNF‑08 | Acceso desde cualquier dispositivo | El sistema funciona desde el navegador de una computadora, tableta o celular, sin instalar programas. |
| RNF‑09 | Mensajes claros | Ante un error (por ejemplo, un código de medidor repetido), el sistema explica qué pasó y, cuando es posible, cómo corregirlo. |
| RNF‑10 | Confirmación de acciones importantes | Eliminar un vecino o una medición, cerrar una medición, deshabilitar un medidor y confirmar un pago piden confirmación antes de ejecutarse. |
| RNF‑11 | Documentos listos para imprimir | Planillas, recibos y reportes se generan en PDF con formato de hoja A4. |

### 6.3 Confiabilidad e integridad de la información

| ID | Requerimiento | Descripción |
|---|---|---|
| RNF‑12 | Cálculos automáticos | Consumos, montos y totales los calcula siempre el sistema, nunca se escriben a mano, para evitar errores. |
| RNF‑13 | Historial preservado | Las deudas anuladas y los medidores deshabilitados se conservan en el registro para permitir revisiones y auditorías. |
| RNF‑14 | Información consistente | Las reglas se aplican en el servidor. Una medición cerrada no acepta lecturas, una deuda pagada no se anula y un código de medidor no se repite, aunque dos usuarios trabajen al mismo tiempo. |
| RNF‑15 | Montos exactos | Los montos se guardan en centavos para evitar errores de redondeo en sumas y reportes. |

### 6.4 Disponibilidad y mantenimiento

| ID | Requerimiento | Descripción |
|---|---|---|
| RNF‑16 | Disponible en internet | El sistema está publicado en servicios en la nube y se accede desde cualquier lugar con conexión a internet. |
| RNF‑17 | Ambiente de pruebas separado | Los cambios se prueban en un ambiente de desarrollo con datos de prueba antes de publicarse, sin afectar la información real. |
| RNF‑18 | Pruebas automáticas | Antes de publicar una nueva versión se ejecutan pruebas automáticas que verifican las funciones principales. |
| RNF‑19 | Crecimiento ordenado | El sistema está organizado por módulos, de modo que se puedan agregar nuevas funciones (ver sección 8) sin rehacer lo existente. |

---

## 7. Reglas del servicio (resumen)

- Cada gestión tiene **seis bimestres**, y en cada bimestre se lee **una vez** cada medidor.
- **Consumo** = lectura actual − lectura anterior (nunca negativo).
- **Tarifa:** hasta 20 m³ → Bs. 20 fijos; más de 20 m³ → Bs. 1 por m³.
- Cada deuda se **paga completa** y genera **un recibo** con número correlativo y código QR.
- Un medidor **no leído** no se cobra: su deuda se **anula**.
- Una medición **cerrada** ya no admite cambios.

---

## 8. Fuera del alcance de esta versión

Estas funciones fueron identificadas, pero no están incluidas en la versión actual:

- Registro de reuniones de la OTB y control de asistencia de los vecinos.
- Cobros distintos al consumo de agua (multas, aportes, cuotas extraordinarias).
- Pagos parciales de una deuda y formas de pago distintas al efectivo.

---

## 9. Estado actual

Todas las funciones descritas en la sección 5 están **disponibles**. Están **en proceso de mejora**:

- La protección del acceso y los permisos por tipo de usuario (RNF‑01, RF‑04 y RNF‑06) en todos los módulos. Hoy están aplicados en el módulo de vecinos; se están extendiendo a mediciones, medidores y pagos.
- La ampliación de las pruebas automáticas (RNF‑18) a todos los módulos.

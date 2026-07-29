# Informe técnico — Análisis de ofertas para la PTARIT de BRINSA (Proyecto P2509)

**Proyecto:** P2509 — PTARIT · **Documento:** informecontenido.md · **Fecha:** 2026-07-29
**Elaborado por:** Consultoría de procesos (DML) · **Estado:** Revisión 0 — en curso

---

## 1. Objetivo

El presente informe consolida el análisis técnico del proceso de contratación de la planta de
tratamiento de aguas residuales industriales (PTARIT) de 25 m³/día para la planta de BRINSA
ubicada en el km 6 de la vía Cajicá–Zipaquirá (Cundinamarca), documentando las bases de diseño
del pliego, la metodología de evaluación aplicada, los resultados obtenidos para la oferta de
INCOMIX/ENGENOVO y la revisión preliminar de la oferta de ERCA S.A.S., con el fin de soportar
la decisión de adjudicación y definir las acciones pendientes del proceso.

## 2. Alcance

El análisis comprende la revisión integral de los tres documentos que conforman el expediente
del proceso: el pliego de condiciones P2509-PR-ESP-001 rev 1, el libro de evaluación de ofertas
P2509-PR-EV-001 R0 y la oferta técnico-económica ERCA COT-697-26. Quedan fuera del alcance la
verificación de la Tabla 2 del pliego (calidad de efluente requerido, contenida como imagen no
legible en la extracción), la evaluación formal de la oferta ERCA en el libro de evaluación y la
verificación PFD contra P&ID, actividades identificadas como pendientes en la sección 8.

## 3. Documentos analizados

La Tabla 1 relaciona los documentos del expediente, su custodia dentro de la estructura del
proyecto y su estado de análisis.

Tabla 1. Documentos del expediente del proceso P2509.

| Documento | Código / rev. | Ubicación | Estado |
|---|---|---|---|
| Pliego de condiciones (términos de referencia) | P2509-PR-ESP-001 rev 1, 2026-03-27 | `documentos/01_pliego/` | Analizado |
| Libro de evaluación de ofertas | P2509-PR-EV-001 R0, 2026-07-10 | `documentos/03_evaluacion/` | Analizado |
| Oferta técnico-económica ERCA S.A.S. | COT-697-26, 2026-07-08 | `documentos/02_ofertas/` | Analizado (revisión preliminar) |
| Diagrama de flujo de proceso | P2509-PR-PL-001 rev 3 | No incluido en el expediente | Pendiente de solicitud |

## 4. Bases de diseño

La PTARIT debe procesar 25 m³/día de efluentes provenientes de los enjuagues y lavados CIP de la
planta de productos de limpieza y cuidado del hogar, del tanque subterráneo y del tanque negro,
este último portador de la corriente del foso de la planta de hipoclorito con cloro libre de
hasta 100 mg/L. El efluente tratado se destina a reuso interno como agua de reposición de la
torre de enfriamiento TG4, a través del tanque TK-500, por lo que la calidad de salida queda
referenciada a la guía CTI WTB-148 además de la normativa ambiental aplicable (Decreto 1076 de
2015, Resolución 0631 de 2015 y Resolución 1256 de 2021). El diseño debe garantizar la operación
con desviaciones de hasta +10 % en caudal y +20 % en carga orgánica del afluente.

La Tabla 2 resume las bases de diseño congeladas derivadas del pliego. La caracterización
detallada del afluente (muestreo del 25 al 30 de agosto de 2025) presenta un afluente de alta
salinidad (SDT ≈ 3 260 mg/L, cloruros ≈ 1 512 mg/L en la corriente subterránea), carga orgánica
moderada (DQO ≈ 266 mg/L en el acopio PCH3; ≈ 2 312 mg/L en el tanque negro) y pH extremos por
corriente (≈ 5 en aguas subterráneas; ≈ 11,5 en el tanque negro), condiciones que gobiernan la
selección de materiales y la necesidad de remoción de sólidos disueltos totales.

Tabla 2. Bases de diseño congeladas (pliego P2509-PR-ESP-001 rev 1).

| Parámetro | Valor | Fuente |
|---|---|---|
| Caudal de diseño | 25 m³/día | ESP §8 |
| Márgenes de garantía | +10 % caudal; +20 % carga orgánica | ESP §8, §10 |
| Tren prescrito | Decloración → DAF → MBR aerobio → línea de lodos (≥ 10 h) | ESP §12.1 |
| Decloración | 100 mg/L → < 0,1 mg/L cloro libre (ORP < +50 mV), prueba de 8 h | ESP §7 |
| Sitio | 2 558 msnm, 16 °C, HR 67 %, sísmica intermedia (NSR-10) | ESP §4 |
| Energía | 480 VAC, 60 Hz; control 24 VDC; motores IE4 | ESP §12.4, §13 |
| Redundancia | Stand-by en todas las etapas de bombeo; operación automática | ESP §13 |
| Obra civil | Excluida; la ejecuta BRINSA | ESP §7 |
| Normativa | Res. 0631/2015, Res. 1256/2021, Decreto 1076/2015, licencia ambiental | ESP §6 |

## 5. Metodología de evaluación

La evaluación de ofertas adoptada por DML (libro P2509-PR-EV-001 R0) pondera cuatro criterios:
tecnología y capacidad de planta (0,25), calidad del agua producto (0,35), suministros y
materialidad (0,25) y análisis económico (0,15). Cada ítem se califica con una escala ternaria
(cumple = 1; parcial = 0,5; no cumple = 0) y la puntuación global se obtiene como la suma
ponderada de los puntajes parciales, según la ecuación (1):

PG = Σᵢ wᵢ · pᵢ                                                                        (1)

donde PG es la puntuación global, wᵢ el peso del criterio i y pᵢ su puntaje parcial. La escala
de aceptación clasifica las ofertas en tres categorías: A (≥ 96 %, equipos premium), B
(85–95 %, técnicamente aceptable con observaciones) y C (< 85 %, no recomendable sin rediseño
o aclaraciones mayores). El puntaje económico se calcula como la razón entre el valor de
referencia de la ingeniería (USD 385 000) y el precio ofertado. La calidad del agua producto se
contrastó parámetro a parámetro (16 en total) contra la guía CTI WTB-148 para agua de
reposición de torres de enfriamiento.

## 6. Resultados

### 6.1 Evaluación de la oferta INCOMIX/ENGENOVO

La oferta de INCOMIX, con ENGENOVO como socio tecnológico ejecutor de la ingeniería y la
puesta en marcha, propone el tren tamiz de cepillos (malla de 0,5 mm) → decloración química →
DAF ECT-05 (27,5 m³/día) → MBR de membranas planas de ultrafiltración FS100 (27 m³/día) →
electrodiálisis reversa EDR Q-100X (36 m³/día). La etapa EDR es una adición del oferente no
exigida por el pliego, incorporada para alcanzar el límite de sólidos disueltos totales del
reuso. El precio total del sistema completo es USD 537 560 CIF, un 39,6 % superior a la
referencia de la ingeniería, con la particularidad de que bloques contractualmente obligatorios
(pretratamiento, decloración, MBR y EDR) fueron cotizados como opcionales.

La Tabla 3 presenta los puntajes obtenidos. La puntuación global de 0,6998 (ecuación 1)
clasifica la oferta en la **categoría C: no recomendable sin rediseño o aclaraciones mayores**.

Tabla 3. Resultados de la evaluación de la oferta INCOMIX/ENGENOVO.

| Criterio | Peso | Puntaje | Observación principal |
|---|---|---|---|
| Tecnología – capacidad | 0,25 | 0,9500 | Tanque de aireación/MBR de 26 m³ frente a 40 m³ exigidos |
| Calidad agua producto | 0,35 | 0,5625 | DQO, DBO₅, TDS y nitrógeno total sobre CTI WTB-148 |
| Suministros y materialidad | 0,25 | 0,6321 | Acero al carbón en zona corrosiva; materiales sin especificar |
| Análisis económico | 0,15 | 0,7162 | USD 537 560 frente a USD 385 000 de referencia |
| **Global** | 1,00 | **0,6998** | Categoría C |

Las no conformidades de calidad de agua concentran el mayor peso de la desaprobación: DQO
garantizada < 100 mg/L frente a < 50 mg/L de referencia, DBO₅ < 50 mg/L frente a < 25 mg/L,
TDS < 1 100 mg/L frente a < 300 mg/L y nitrógeno total < 40 mg/L frente a < 5 mg/L, además de
cinco parámetros sin valor garantizado (dureza de calcio, alcalinidad, sílice, sulfatos y hierro
total). El libro de evaluación documenta diez desviaciones, entre las que se destacan la
ausencia de balances de masa completos y de balance de TDS, la exclusión de equipos que
transfiere costos e interfaces críticas al cliente (filtro prensa, tanques pulmón, tanque de
homogeneización), la falta de identificación de normas de fabricación y la ausencia de garantía
contractual de calidad de agua y de funcionalidad de la planta como unidad paquete.

### 6.2 Revisión preliminar de la oferta ERCA S.A.S. (COT-697-26)

La oferta de ERCA, radicada el 8 de julio de 2026 por COP 931 814 920 (sin IVA, con transporte
incluido), propone un tiempo de ejecución de 120 días calendario y un tren conformado por
decloración química, cribado fino rotativo, trampa de grasas, DAF de 3 m³, bloque MBR de 40 m³
en cuatro cámaras (anóxica, pre-aireación, aireación secundaria y tanque de membranas de
ultrafiltración externo de 18 m³) y línea de lodos con digestor aerobio, espesador y filtro
prensa de 4 m². La oferta cumple en lo sustancial las condiciones comerciales del pliego (pago
a 60 días, acompañamiento 24/7 el primer mes, capacitación de 15 días, pruebas FAT/SAT y dossier
de calidad en español).

La revisión preliminar identificó las inconsistencias técnicas siguientes, que deberán
elevarse como solicitudes de aclaración antes de incorporar la oferta al libro de evaluación:

1. La calidad de efluente prometida (Tabla 3 de la oferta) es químicamente inviable: una
   alcalinidad de 0,5–2,8 mg/L CaCO₃ es incompatible con el pH de 7,5–8,3 declarado, y la tabla
   no referencia la Resolución 0631 de 2015 ni la guía CTI WTB-148.
2. El tren propuesto carece de etapa de remoción de sólidos disueltos (no incluye EDR ni ósmosis
   inversa), por lo que la conductividad de salida prometida (538–1 560 µS/cm) no es alcanzable
   con un afluente de SDT ≈ 3 260 mg/L; es la misma debilidad que motivó la incorporación del
   EDR en la oferta de INCOMIX.
3. La descripción del MBR es contradictoria: se denomina "reactor anaerobio" siendo aerobio y se
   mezclan las configuraciones de microfiltración y ultrafiltración, lo que evidencia texto
   genérico de catálogo sin adaptación al proyecto.
4. El esquema de aireación es confuso: un aireador mecánico sumergible de 25 HP coexistiendo con
   un soplador de apenas 1,5 kW (130 m³/h) para un bloque biológico de 40 m³ requiere verificación
   del balance de oxígeno.
5. Se citan condiciones eléctricas discordantes con el sitio: acometida a 460 VAC (el pliego
   especifica 480 VAC) y filtro prensa a 380 V y 50 Hz (el sitio opera a 60 Hz).
6. Las condiciones del sitio declaradas por el oferente (2 605 msnm, 14 °C, HR 78 %) difieren de
   las del pliego (2 558 msnm, 16 °C, HR 67 %), lo que sugiere bases copiadas de otra fuente.
7. La validez de la oferta es de 30 días calendario desde su radicación, por lo que vence en
   torno al 7 de agosto de 2026; su vigencia debe verificarse antes de evaluarla.

## 7. Discusión

El proceso presenta tres brechas que condicionan la solidez de la adjudicación. En primer
lugar, el pliego carece de la tabla numérica de calidad de efluente requerido (Tabla 2 del
documento, contenida como imagen) y deja campos sin definir (tiempo de ejecución, garantías,
adjudicación), lo que impide exigir garantías de proceso numéricamente verificables y explica
que cada oferente haya interpretado la calidad de salida a su manera: INCOMIX la resolvió
añadiendo el EDR y ERCA la ignoró prometiendo valores inalcanzables. En segundo lugar, la
comparación económica entre oferentes no es directa: la referencia de la ingeniería y la oferta
INCOMIX están en dólares CIF, mientras la oferta ERCA está en pesos colombianos sin
desagregación de precio, por lo que la evaluación formal de ERCA exige definir la tasa de cambio
y la fecha de corte, y solicitar el desglose por sistemas. En tercer lugar, la salinidad del
afluente (SDT ≈ 3 260 mg/L, cloruros > 1 500 mg/L) gobierna tanto la calidad del reuso como la
materialidad: la evaluación ya demostró que el acero al carbón es inaceptable en este servicio y
que la referencia SS316L/FRP viniléster/PVDF debe mantenerse como exigencia para cualquier
oferente.

## 8. Conclusiones

1. La oferta de INCOMIX/ENGENOVO obtuvo una puntuación global de 0,6998, categoría C, y no es
   recomendable sin rediseño o aclaraciones mayores; sus debilidades críticas son la calidad de
   agua garantizada frente a CTI WTB-148, la materialidad y la ausencia de garantías de
   desempeño.
2. La oferta de ERCA S.A.S. se encuentra pendiente de evaluación formal; la revisión preliminar
   evidencia siete inconsistencias técnicas que deben aclararse, siendo las más críticas la
   ausencia de remoción de TDS y la inviabilidad química de la calidad de efluente prometida.
3. Es prioritario obtener de BRINSA la Tabla 2 del pliego (calidad de efluente requerido) y
   cerrar los campos "XX" del documento, pues sin ellos no existen garantías de proceso
   exigibles de manera uniforme a los oferentes.
4. Antes de la evaluación comparativa deben definirse la tasa de cambio y fecha de corte para la
   conversión COP/USD, exigirse a ERCA la desagregación de su precio por sistemas y verificarse
   la vigencia de su oferta.
5. Las actividades pendientes del expediente son: evaluación de ERCA en el libro
   P2509-PR-EV-001, verificación PFD contra P&ID (hoja 6 del libro, vacía) y solicitud del
   diagrama P2509-PR-PL-001 rev 3, citado por el pliego pero no incluido.

## 9. Referencias

1. BRINSA / DML. *Términos de referencia — pliego de condiciones e instrucciones a los
   proponentes*, P2509-PR-ESP-001, rev. 1, 27 de marzo de 2026.
2. DML. *Evaluación de ofertas PTART*, P2509-PR-EV-001, rev. 0, 10 de julio de 2026 (libro
   Excel con fórmulas vivas).
3. ERCA S.A.S. *Oferta técnico-económica COT-697-26 — diseño, construcción, suministro, montaje,
   comisionamiento y puesta en marcha de la PTARI Cajicá*, Bogotá D.C., 8 de julio de 2026.
4. Cooling Technology Institute. *CTI Guideline WTB-148 — Water quality for cooling towers*
   (referencia de calidad de agua de reposición adoptada en la evaluación).
5. Ministerio de Ambiente y Desarrollo Sostenible (Colombia). Resolución 0631 de 2015;
   Resolución 1256 de 2021; Decreto 1076 de 2015.

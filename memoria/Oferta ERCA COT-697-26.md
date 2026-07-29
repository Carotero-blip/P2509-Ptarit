---
tags: [P2509, oferta, ERCA]
aliases: [ERCA, COT-697-26]
---
# Oferta ERCA S.A.S — COT-697-26

Archivo: `documentos/02_ofertas/ERCA COT-697-26.pdf` (17 pp.).
Extracción: `task/extract/ERCA.txt`.
**EVALUADA** en `documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx`
(2026-07-29) para el [[Proyecto P2509 PTARIT]]. Contra las [[Bases de diseño PTARIT]].

## Resultado de la evaluación (P2509-PR-EV-002 R0)
- Puntajes: tecnología 0,6750; calidad agua 0,4688; suministros 0,3541; económico 1,3222
  (>1: precio COP 931.814.920 / TRM 3.200 = USD 291.192,16, bajo la referencia USD 385.000).
- **Global 0,6197 (62,0 %) → categoría C: NO recomendable sin rediseño o aclaraciones mayores**
  (peor que INCOMIX: 0,6998). 10 desviaciones registradas.
- Causas principales: sin desalinización (grupo EDR del criterio 3 en cero), 7 parámetros de
  calidad sin valor garantizado + 3 sobre límite CTI WTB-148, precio sin desagregación.
- Matriz ítem a ítem: `task/matriz_evaluacion_erca.md`; auditoría (10/10 PASS):
  `task/auditoria_P2509-PR-EV-002.md`.

## Ficha
- Fecha: Bogotá, 2026-07-08. Firma: Juan Camilo Bedoya Vásquez, Director de proyectos.
- Encabezado del formato: "FEBRERO 2024" (plantilla vieja, dato menor).
- **Validez: 30 días calendario → vence ~2026-08-07** (verificar vigencia).

## Condiciones comerciales
- Valor: **COP 931.814.920** (sin IVA, incluye transporte). Item único, sin desagregación.
- Pago: 60 días desde radicación de factura aceptada (= pliego).
- Ejecución: **120 días calendario** (60 equipos en sitio + 30 montaje + 30 precomisionamiento/
  comisionamiento/sintonización/capacitación).
- Acompañamiento 24/7 el primer mes de operación; capacitación 15 días (= pliego).
- Exclusiones ERCA: obra civil, acometida **460 VAC** (⚠️ el pliego dice 480 VAC — discrepancia),
  punto hidráulico, áreas/encerramiento, laboratorio, operarios del cliente.
- Garantías: FAT en fábrica con interventoría, SAT en sitio, dossier en español (manuales,
  as-built, datasheets, certificados de calibración, registros NDT/estanqueidad); acta de entrega
  sujeta a cumplimiento de parámetros de vertimiento/reuso.

## Tren ofertado
1. Decloración (bisulfito, lazo ORP/pH, tanque FRP/HDPE con TRH 15 min + tanque complementario).
2. Cribado fino (tamiz rotativo automático, inoxidable).
3. Trampa de grasas (rectangular, 2 m³, FRP) — TRH ≈1,9 h a flujo continuo: justo.
4. DAF (1 unidad FRP, 3 m³, bomba saturación multifase 1 HP 0,75 kW 22 L/min, 3 dosificadoras,
   controlador pH).
5. Bloque MBR de **40 m³** en 4 cámaras: anóxica → pre-aireación (aireador mecánico sumergible
   **25 HP**) → aireación secundaria (difusores burbuja fina 9" EPDM, soplador 1,5 kW 130 m³/h
   40 kPa) → tanque de membranas UF externo (18 m³: 13,5 biológico + 4,5 membranas;
   1–5 cassettes fibra hueca; extracción por bomba de succión al vacío).
6. Lodos: digestor aerobio → espesador (autonomía ≥10 h) → filtro prensa (4 m², 9 placas
   500×500, torta 30 mm, 6 bar, hidráulico 2,2 kW 380 V 50 Hz ⚠️ vs. 480 V/60 Hz del sitio).
7. Tablero eléctrico fuerza y control (cofre cold-rolled; el pliego exige tableros plásticos).

## Homogeneización y recepción
- Tanque homogeneización FRP 25 m³ con agitador vertical + aireación + dosificación de pH (= pliego).
- Tanque de recepción/almacenamiento FRP 30 m³ con bombeo dúplex alternado (= TK-301 del P&ID).

## Inconsistencias detectadas (a elevar como aclaraciones)
1. **Tabla 3 (efluente prometido) químicamente inviable**: alcalinidad 0,5–2,8 mg/L CaCO₃ con
   pH 7,5–8,3 es incompatible; además no cita Res. 0631/2015 ni CTI WTB-148.
2. **Sin etapa de remoción de TDS** (no hay EDR/RO): promete conductividad de salida
   538–1 560 µS/cm con afluente SDT ≈3 260 mg/L y cloruros ≈209–478 mg/L — el tren propuesto
   no remueve sales disueltas. Misma debilidad que motivó el EDR de INCOMIX.
3. Texto del MBR contradictorio: "reactor anaerobio" (Tabla 10) siendo aerobio; mezcla
   microfiltración/ultrafiltración y cassettes/tanque externo (texto genérico de catálogo).
4. Aireación confusa/redundante: aireador sumergible 25 HP + soplador de apenas 1,5 kW
   (130 m³/h) para un bloque de 40 m³ — verificar balance de oxígeno.
5. DAF de 3 m³ con bomba saturación de 1,3 m³/h: verificar TRH y carga superficial vs. 25 m³/día.
6. Acometida citada como 460 VAC (pliego: 480 VAC); filtro prensa 380 V/50 Hz (sitio: 60 Hz).
7. Bases de diseño del sitio con valores distintos al pliego (2 605 msnm, 14 °C, HR 78 %
   vs. pliego 2 558 msnm, 16 °C, 67 %) — probablemente copiadas de otra fuente.

## Evaluación pendiente
- Incorporar al libro Excel (columnas K–R de `0. RESUMEN`); definir comparación COP vs. USD
  (TRM y fecha de corte) — ver [[Preguntas abiertas]].

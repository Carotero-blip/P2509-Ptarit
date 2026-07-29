---
tags: [P2509, evaluacion, documento-fuente]
aliases: [EV-001, libro de evaluación]
---
# Evaluación de ofertas P2509-PR-EV-001 R0

Archivo: `documentos/03_evaluacion/P2509-PR-EV-001-R0i- Evaluacion Ofertas PTART.xlsx`.
Documento del
[[Proyecto P2509 PTARIT]]. Fórmulas vivas (`SUMPRODUCT`, `IF` ternario); sin macros ni vínculos
externos.

> **Documento hermano:** la evaluación de la [[Oferta ERCA COT-697-26]] se generó como libro
> nuevo `P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx` (2026-07-29) usando este como
> plantilla sin modificarlo (SHA-256 verificado). Resultado ERCA: global 0,6197 → categoría C.

## Ficha
- Revisión CERO (0), 2026-07-10. Elaboró L. Londoño / Revisó C. Otero / Aprobó H. Rosero.
- Evalúa **un solo oferente**: [[Oferta INCOMIX-ENGENOVO]]. La [[Oferta ERCA COT-697-26]] se
  evaluó aparte en el documento nuevo P2509-PR-EV-002 R0 (2026-07-29).

## Metodología (hoja `0. RESUMEN`)
| Criterio | Peso | Puntaje INCOMIX |
|---|---|---|
| 1. Tecnología – capacidad planta | 0,25 | 0,9500 |
| 2. Calidad agua producto | 0,35 | 0,5625 |
| 3. Suministros & materialidad | 0,25 | 0,6321 |
| 4. Análisis económico | 0,15 | 0,7162 |
| **Global (SUMPRODUCT)** | 1,00 | **0,6998** |

- Escala por ítem: Cumple = 1 / Parcial = 0,5 / No cumple = 0.
- Escala de aceptación: A ≥96 % premium; B 85–95 % aceptable con observaciones;
  **C <85 % no recomendable sin rediseño o aclaraciones mayores** → INCOMIX cae en **C**.

## Hojas
- `0. RESUMEN`: ponderaciones, puntaje global, escala.
- `DESVIACIONES`: 10 observaciones (IDs no secuenciales: 1,2,3,4,9,5,6,7,8,10).
- `1. TECNOLOGIACAPACIDAD PLANTA`: 11 subítems vs. P&ID BRINSA. Única deducción: tanque
  aireación/MBR 40 m³ exigido vs. 26 m³ ofertado (Parcial).
- `2. CALIDAD AGUA P_TERM`: 16 parámetros vs. **CTI WTB-148**. No cumple: DQO <100 (ref. <50),
  DBO₅ <50 (ref. <25), TDS <1 100 (ref. <300), N total <40 (ref. <5). Sin valor: dureza Ca,
  alcalinidad, sílice, sulfatos, hierro total.
- `3. SUMINISTROS & MATERIALIDAD`: 67 ítems, 6 grupos (pretratamiento 0,025; decloración 0,05;
  DAF 0,15; MBR 0,40; EDR 0,30; generales 0,075). Por ítem: alcance ×0,8 + material ×0,2.
  Referencia DML (col. M): SS316L, FRP viniléster, PVDF, HDPE PE100 SDR17.
- `4. ANALISIS ECONOMICO`: puntaje = referencia/oferta = 385.000/537.560 = 0,7162.
  Pesos de referencia suman 0,925 (≠1, inconsistencia menor sin efecto).
- `5. SUMINISTROS BRINSA`: alcances del cliente (tanque recibo 30 m³ concreto/Novolac o FRP VE,
  bomba SS316L/Duplex 2205, tanque efluente 20 m³, químicos, ~40 kW instalados, EDR 2 kWh/m³).
- `6. PFD & P&ID`: **vacía — verificación pendiente**.
- Ocultas: `EXW a DAP` (ejercicio de importación de otra partida, sin vínculo al precio INCOMIX)
  y `Sistema Filtraccion` (nota de estudio de tecnologías de filtración).

## Desviaciones registradas (hoja `DESVIACIONES`, resumen)
1. Faltan balance de masa completo, balance TDS/cloruros/sodio, respaldo de remoción de
   tensoactivos, validación de volúmenes/TRH, recuperación garantizada del EDR, consumos
   específicos garantizados.
2. Bloques obligatorios cotizados como "opcionales" → precio real del sistema completo:
   USD 537.560.
3. Equipos excluidos: analizador cloro residual, filtro prensa (confusión: figura incluido y
   excluido), tanque homogeneización, tanque de lodos, tanques pulmón 02/03, tanques agua
   tratada/rechazo/enjuague → riesgo crítico de interfaz con PLC central.
4. Calidad de salida sobre lo admisible para torres (DQO, DBO, TDS, N).
5. ~95 % de equipos críticos sin material explícito; acero al carbón en zona corrosiva.
6. Sin especificación de tubería/válvulas de dosificación, MBR y EDR.
7. Sin normas ASTM/ASME/AWWA/ISO/EN identificadas.
8. Faltan: listado de vendors, MTO, listado de válvulas, piping class, lista de instrumentos,
   especificaciones de materiales, balance de masa/PFD, consumo eléctrico.
9. Sin valores para dureza Ca, alcalinidad, sílice, sulfatos, hierro total.
10. Sin garantía contractual de calidad de agua ni de funcionalidad de la planta como paquete.

## Notas de integridad del libro
- Glifos rotos ("�", "Ä") por codificación; codificar con cuidado al editar.
- Tiempos de entrega no registrados en ninguna hoja.
- Hoja oculta `EXW a DAP` mezcla análisis ajeno (USD 817.000 FOB "TORRE") — ignorar.

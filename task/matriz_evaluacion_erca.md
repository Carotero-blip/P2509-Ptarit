# Matriz de evaluación — Oferta ERCA COT-697-26 (base del llenado de P2509-PR-EV-002 R0)

Convención de marcas (idéntica a EV-001): Cumple = 1; Parcial = 0,5 ("no indica", ambiguo o
declarado sin especificación); No cumple = 0 ("no ofertado" o "declara valor que supera el
límite"). Evidencia: `ERCA.txt` = extracción de la oferta; `ESP.txt` = extracción del pliego.
Valoración hoja 3: L = 0,8·alcance + 0,2·material.

## Hoja 1 — Tecnología y capacidad (11 ítems)

| Fila | Ítem | Marca | Valor oferta ERCA | Evidencia |
|---|---|---|---|---|
| 3 | Tecnología (tren) | Parcial | Decloración → cribado → trampa de grasas → DAF → MBR 40 m³ → lodos. Sin tanque de desinfección (ESP §12.1.C exige) y sin etapa de remoción de TDS; texto MBR contradictorio ("anaerobio") | ERCA.txt:110-175, 561; ESP.txt §12.1 |
| 6 | Capacidad DAF | Cumple | Planta 25 m³/día; celda DAF 3 m³, bomba saturación 1,3 m³/h | ERCA.txt:51-55, 319-366 |
| 7 | Capacidad MBR | Cumple | Bloque biológico modular 40 m³, 4 cámaras | ERCA.txt:140-154 |
| 8 | TK-301 ecualización 30 m³ | Cumple | Tanque de recepción/almacenamiento FRP 30 m³, bombeo dúplex | ERCA.txt:234-248 |
| 9 | TK-302 pulmón primario 10 m³ | No cumple | No ofertado (no figura en la oferta) | ERCA.txt (ausente) |
| 10 | Tanque de decloración | Parcial | TRH 15 min declarado; volumen no especificado; tanque complementario sin datos | ERCA.txt:202-207 |
| 11 | Tanque aireación + MBR 40 m³ | Cumple | Bloque de 40 m³ en 4 cámaras (tanque membranas 18 m³: 13,5 biológico + 4,5 membranas) | ERCA.txt:140-154, 561-571 |
| 12 | P-002 alimentación MBR 1,2 m³/h | Parcial | "Bombas centrífugas norma ANSI, motores IE4" sin caudal declarado | ERCA.txt:133-135 |
| 13 | P-003 achique (peso 0) | Cumple | N/A — fuera de límite de batería (misma convención de EV-001) | Plantilla EV-001 |
| 14 | P-004 lodos 3 m³/h @ 4 bar | Parcial | "Bomba de cavidad progresiva o diafragma" — tipo ambiguo, sin caudal/presión | ERCA.txt:171-173 |
| 15 | P-006 permeado 1,2 m³/h | Parcial | "Bomba de succión por vacío" sin datos de caudal | ERCA.txt:151-154 |

Estimado H16 = 0,5·0,5 + 0,1 + 0,1 + 0,075 + 0 + 0,0125 + 0,1 + 0,0125 + 0 + 0,0125 + 0,0125 = **0,675**

## Hoja 2 — Calidad de agua producto (16 parámetros, referencia CTI WTB-148)

Fuente de valores ERCA: Tabla 3 de la oferta (ERCA.txt:73-95).

| Fila | Parámetro | Valor ERCA | Referencia | Marca | Observación |
|---|---|---|---|---|---|
| 3 | pH | 7,5 – 8,3 | 6,5 – 8,5 | Cumple | Dentro de rango |
| 4 | DQO | No indica | < 50 mg/L | Parcial | Sin valor garantizado |
| 5 | DBO₅ | No indica | < 25 mg/L | Parcial | Sin valor garantizado |
| 6 | Aceites y grasas | No indica | < 1,0 mg/L | Parcial | Sin valor garantizado pese a trampa + DAF |
| 7 | Sólidos sedimentables | No indica | No detectable | Parcial | Sin valor garantizado |
| 8 | TDS | Conductividad 538,4 – 1.560 µS/cm (≈ TDS 350 – 1.000 mg/L) | < 300 mg/L | No cumple | Supera el límite; inalcanzable sin desalinización con afluente SDT ≈ 3.260 mg/L |
| 9 | SST | 3,1 – 13,1 mg/L | < 10 mg/L | No cumple | Valor máximo garantizado supera el límite |
| 10 | Tensoactivos | No indica | < 0,5 mg/L | Parcial | Crítico en efluente de detergentes (SAAM afluente 2,66 mg/L) |
| 11 | Cloruros | 209,1 – 477,9 mg/L | < 50 mg/L | No cumple | Supera el límite; riesgo de corrosión en torre |
| 12 | Nitrógeno total | No indica | < 5 mg/L | Parcial | Sin valor; afluente 26,4 mg/L |
| 13 | Cloro residual | No indica en Tabla 3 (proceso promete < 0,1 mg/L tras decloración) | < 0,1 mg/L | Parcial | La promesa de proceso no figura como garantía de salida |
| 14 | Dureza de calcio | 19,1 – 43,2 mg/L CaCO₃ | < 50 mg/L | Cumple | Dentro de límite (dureza total reportada) |
| 15 | Alcalinidad total | 0,5 – 2,8 mg/L CaCO₃ | < 100 mg/L | Parcial | Numéricamente baja pero químicamente inviable con pH 7,5–8,3: dato no creíble |
| 16 | Sílice | No indica | < 30 mg/L | Parcial | Sin valor garantizado |
| 17 | Sulfatos | No indica | < 50 mg/L | Parcial | Afluente 890 mg/L; sin valor de salida |
| 18 | Hierro total | No indica (reporta "metales pesados" agregados 6,8 – 55,1 µg/L) | < 0,1 mg/L | Parcial | Sin desagregación por metal |

Estimado H19 = (2·1 + 11·0,5 + 3·0)/16 = **0,4688**

## Hoja 3 — Suministros y materialidad (67 ítems)

### Pretratamiento (peso grupo 0,025)

| ID | Ítem | Alcance | Material | L | Evidencia / observación |
|---|---|---|---|---|---|
| 1 | Tamiz / estructura / canales | Cumple | Parcial | 0,9 | Tamiz rotativo automático en "acero inoxidable" sin grado (ERCA.txt:122-125, 250-262). Indicar SS316L + ASTM |

### Decloración (peso grupo 0,05)

| ID | Ítem | Alcance | Material | L | Evidencia / observación |
|---|---|---|---|---|---|
| 2 | Tanque de decloración | Cumple | Parcial | 0,9 | FRP **o** PEAD, TRH 15 min; alternativas sin definir, sin resina/norma (ERCA.txt:202-207) |
| 3 | Tanque preparación bisulfito | Parcial | No cumple | 0,4 | Dosificación descrita, tanque de preparación no explícito (ERCA.txt:226-228) |
| 4 | Agitador tanque bisulfito | Parcial | No cumple | 0,4 | No descrito; solo agitador del tanque de reacción (ERCA.txt:209-211) |
| 5 | Agitador tanque decloración | Cumple | Parcial | 0,9 | Eje vertical "acero inoxidable" sin grado; pliego exige SS316L (ERCA.txt:209-211; ESP.txt §7) |
| 6 | Bomba dosificadora bisulfito | Cumple | Cumple | 1,0 | Bomba de membrana, lazo cerrado ORP; diafragma PTFE y bolas cerámicas (ERCA.txt:226-228, 409-426). Marca no homologada (pliego: Milton Roy) |
| 7 | Tubería dosificación química | No cumple | No cumple | 0 | No descrita |
| 8 | Válvulas químicas | No cumple | No cumple | 0 | No descritas |
| 9 | Analizador cloro residual | Parcial | No cumple | 0,4 | Solo sensores ORP/pH; sin analizador de cloro (ERCA.txt:230-232) |
| 10 | Instrumentación (ORP/pH) | Cumple | No cumple | 0,8 | Sensores ORP + pH en línea, controlador con hold y calibración (ERCA.txt:230-232, 381-401). Partes húmedas sin especificar |
| 11 | Tablero decloración | Parcial | No cumple | 0,4 | Tablero general cold-rolled (ERCA.txt:696-705); pliego exige tableros plásticos RETIE |

### Primario fisicoquímico (peso grupo 0,15; 23 ítems)

| ID | Ítem | Alcance | Material | L | Evidencia / observación |
|---|---|---|---|---|---|
| 12 | Tanque homogeneización | Cumple | Parcial | 0,9 | FRP 25 m³, agitador + aireación + dosificación pH (ERCA.txt:177-194). Sin resina/norma |
| 13 | DAF unidad paquete | Cumple | Parcial | 0,9 | 1 unidad FRP 3 m³, rasqueta, control nivel, 3 dosificadoras (ERCA.txt:319-353) |
| 14 | Flotador | Cumple | Parcial | 0,9 | Celda de flotación FRP (ERCA.txt:328-347) |
| 15 | Vaso de reacción coagulación | Parcial | No cumple | 0,4 | Dosificación de coagulante/floculante "en línea"; sin vaso de reacción (ERCA.txt:134-138) |
| 16 | Bomba efluente crudo | Cumple | No cumple | 0,8 | Bombeo dúplex alternado en recepción (ERCA.txt:243-248). Sin especificación |
| 17 | Bomba dosificadora pH | Cumple | Parcial | 0,9 | Bombas dedicadas neutralización pH (ERCA.txt:188-190); dosificadora PTFE genérica |
| 18 | Bomba coagulante | Cumple | Parcial | 0,9 | 1 de 3 dosificadoras del DAF (ERCA.txt:343) |
| 19 | Bomba floculante | Cumple | Parcial | 0,9 | 1 de 3 dosificadoras del DAF (ERCA.txt:343) |
| 20 | Tanque coagulante | No cumple | No cumple | 0 | No ofertado |
| 21 | Tanque de lodos | Cumple | Parcial | 0,9 | Digestor aerobio + espesador FRP, autonomía ≥10 h (ERCA.txt:169-175, 637-650) |
| 22 | Bomba de clarificado | Parcial | No cumple | 0,4 | Transferencia DAF→MBR no descrita (ERCA.txt:140-141) |
| 23 | Bomba de lodo | Parcial | No cumple | 0,4 | "Cavidad progresiva o diafragma" ambiguo, sin datos (ERCA.txt:171-173) |
| 24 | Filtro de arena | No cumple | No cumple | 0 | No ofertado; MBR lo hace innecesario — formalizar exclusión |
| 25 | Tanque de clarificado | No cumple | No cumple | 0 | No ofertado |
| 26 | Tanque floculante | No cumple | No cumple | 0 | No ofertado (dosificación en línea) |
| 27 | Filtro-colador de línea | No cumple | No cumple | 0 | No ofertado |
| 28 | Tablero DAF | Parcial | No cumple | 0,4 | Tablero general cold-rolled (ERCA.txt:696-705) |
| 29 | Válvula de nivel / empaque / tornillos | No cumple | No cumple | 0 | No especificada |
| 30 | Skid de montaje | No cumple | No cumple | 0 | No mencionado |
| 31 | Válvulas DAF | No cumple | No cumple | 0 | No especificadas |
| 32 | Tuberías y accesorios DAF | No cumple | No cumple | 0 | No especificadas |
| 33 | Bomba de drenaje | No cumple | No cumple | 0 | No mencionada |
| 34 | Filtro prensa | Cumple | Parcial | 0,9 | 4 m², 9 placas 500×500 PP reforzado, 6 bar, hidráulico 2,2 kW (ERCA.txt:665-694). Estructura Q345 (acero al carbón) vs ref. SS304; 380 V/50 Hz vs sitio 60 Hz |

### Secundario biológico MBR (peso grupo 0,40; 15 ítems)

| ID | Ítem | Alcance | Material | L | Evidencia / observación |
|---|---|---|---|---|---|
| 35 | Reactor biológico | Cumple | Parcial | 0,9 | Bloque 40 m³, 4 cámaras, FRP (ERCA.txt:140-154, 561-571). Sin norma de fabricación |
| 36 | Módulos membranas MBR | Cumple | No cumple | 0,8 | Cassettes UF fibra hueca, 1–5 por tanque (ERCA.txt:441-454, 546-554). Polímero de membrana sin especificar (ref. PVDF) |
| 37 | Bomba alimentación MBR | Parcial | No cumple | 0,4 | ANSI/IE4 genérica sin caudal (ERCA.txt:133-135) |
| 38 | Difusores de aireación | Cumple | Cumple | 1,0 | Disco 9" EPDM, >10.155 micro-orificios, 2,5–5 SCFM (ERCA.txt:623-635) |
| 39 | Soplador | Cumple | No cumple | 0,8 | 130 m³/h, 40 kPa, 1,5 kW (ERCA.txt:611-621). Capacidad a verificar contra demanda del bloque de 40 m³ y coexistencia con aireador de 25 HP |
| 40 | Bomba permeado MBR | Cumple | No cumple | 0,8 | Succión por vacío (ERCA.txt:151-154). Sin especificación |
| 41 | Tanque CIP MBR | No cumple | No cumple | 0 | No ofertado |
| 42 | Bomba hipoclorito CIP | No cumple | No cumple | 0 | No ofertada |
| 43 | Bomba producto limpieza CIP | No cumple | No cumple | 0 | No ofertada |
| 44 | Instrumentación MBR | Parcial | No cumple | 0,4 | Instrumentación general de planta descrita; nada específico de MBR (ERCA.txt:190-194) |
| 45 | Pasillo y escalera | Cumple | No cumple | 0,8 | Escalera y plataforma de acceso (ERCA.txt:565-567). Material sin especificar |
| 46 | Tablero MBR | Parcial | No cumple | 0,4 | Tablero general cold-rolled (ERCA.txt:696-705) |
| 47 | Tanque Pulmón 02 | No cumple | No cumple | 0 | No ofertado |
| 48 | Válvulas MBR | No cumple | No cumple | 0 | No especificadas |
| 49 | Tuberías interconexión MBR | No cumple | No cumple | 0 | No especificadas |

### Desalinización EDR (peso grupo 0,30; 16 ítems, IDs 50–65)

ERCA **no ofrece etapa de desalinización** (ni EDR ni ósmosis inversa): los 16 ítems quedan en
alcance No cumple / material No cumple (L = 0). La etapa no es exigida explícitamente por el
pliego (§12.1 llega hasta MBR + desinfección), pero la referencia de diseño DML la incluye por
ser imprescindible para la meta de reuso (TDS < 300 mg/L con afluente SDT ≈ 3.260 mg/L).
Se registra como desviación estructural N.° 1 y se mantiene la ponderación de la plantilla
(convención EV-001: ítems con flag opcional = 0 igual puntúan).

### Generales (peso grupo 0,075)

| ID | Ítem | Alcance | Material | L | Evidencia / observación |
|---|---|---|---|---|---|
| 66 | Supervisión montaje, entrenamiento, puesta en marcha | Cumple | Cumple (N/A) | 1,0 | Montaje + comisionamiento + 24/7 primer mes + capacitación 15 días (ERCA.txt:749-770, 833-839) |
| 67 | Ingeniería | Cumple | Cumple (N/A) | 1,0 | Ingeniería de detalle previa a fabricación para aprobación del cliente (ERCA.txt:772-777) |

Estimado L71 = 0,9·0,025 + 5,2·0,005 + 9,6·(0,15/23) + 6,3·(0,40/15) + 0 + 0,075
= 0,0225 + 0,026 + 0,0626 + 0,168 + 0 + 0,075 = **0,3541**

## Hoja 4 — Análisis económico

- Precio ERCA: COP 931.814.920, ítem único sin desagregación (ERCA.txt:720-735).
- TRM definida por el evaluador: 3.200 COP/USD → **USD 291.192,16** (291.192,1625 exacto).
- Llenado: fila 4 = "Sistema completo PTARI (ítem único, sin desagregación — desviación N.° 3)",
  E4 = 291.192,16; filas 5–8 = "No desagregado por el oferente", E = 0; D9 = 385.000 (intacto).
- Puntaje E11 = 385.000 / 291.192,16 = **1,3221 (>1)**. Se conserva la fórmula de la plantilla;
  se documenta que el puntaje >1 refleja precio inferior a la referencia y que la TRM es un
  supuesto del evaluador (sensibilidad: a 4.200 COP/USD → USD 221.860 → puntaje 1,735).
- Faltan OPEX anual, repuestos 2 años y consumibles exigidos por ESP §20.

## DESVIACIONES (registros para la hoja homónima)

1. TECNOLOGIA — Sin etapa de remoción de TDS (ni EDR ni OI): la conductividad de salida
   prometida (538–1.560 µS/cm) es inalcanzable con el tren ofertado y un afluente de
   SDT ≈ 3.260 mg/L y cloruros > 1.500 mg/L; la meta de reuso CTI WTB-148 no es garantizable.
2. CALIDAD DEL AGUA SALIDA — Tabla 3 de la oferta químicamente inviable: alcalinidad
   0,5–2,8 mg/L CaCO₃ con pH 7,5–8,3; además no garantiza DQO, DBO₅, TDS, N total, tensoactivos,
   cloro residual, sílice, sulfatos ni hierro; cloruros (209–478 mg/L) y SST máx. (13,1 mg/L)
   superan la referencia de torres.
3. ALCANCE / ECONOMÍA — Precio en ítem único sin desagregación por sistemas; faltan OPEX anual,
   refaccionamiento 2 años y consumibles (ESP §20). TRM de conversión definida por el evaluador.
4. TECNOLOGIA — Texto del MBR contradictorio: "reactor anaerobio" siendo aerobio; mezcla MF/UF
   y cassette/tanque externo; evidencia de texto de catálogo no adaptado al proyecto.
5. TECNOLOGIA — Esquema de aireación inconsistente: aireador sumergible de 25 HP coexistiendo
   con soplador de 1,5 kW (130 m³/h) para un bloque de 40 m³; falta balance de oxígeno y
   justificación de redundancia.
6. ELÉCTRICA — Discordancias: acometida citada a 460 VAC (pliego: 480 VAC); filtro prensa
   380 V/50 Hz (sitio: 60 Hz); tablero metálico cold-rolled (pliego: tableros plásticos con
   certificado RETIE).
7. BASES DE DISEÑO — Condiciones del sitio declaradas (2.605 msnm, 14 °C, HR 78 %) difieren del
   pliego (2.558 msnm, 16 °C, HR 67 %): bases probablemente copiadas de otra fuente.
8. ALCANCE — Sin tanque de desinfección final (ESP §12.1.C) ni analizador de cloro residual en
   el efluente (ESP §12.1.G); sin tanque pulmón primario TK-302 (10 m³) ni tanques de
   coagulante/floculante/clarificado; sin sistema CIP del MBR.
9. NORMAS / DOCUMENTOS — No se citan normas de fabricación (ASTM/ASME/AWWA/ISO/EN); faltan
   datasheets, balance de masa y energía, PFD/P&ID, MTO, listado de válvulas, piping class y
   lista de instrumentos (ESP §20).
10. GARANTÍAS — Sin garantía contractual de calidad de agua tratada para los parámetros del TR
    ni de funcionalidad de la planta como unidad paquete; la aceptación se sujeta a "licencias y
    normativas de vertimientos" sin tabla numérica. Validez de la oferta: 30 días desde
    2026-07-08 (vence ≈ 2026-08-07) — verificar vigencia.

## Global estimado

PG = 0,25·0,675 + 0,35·0,4688 + 0,25·0,3541 + 0,15·1,3221 = 0,1688 + 0,1641 + 0,0885 + 0,1983
= **0,6197 (62,0 %) → Categoría C: NO recomendable sin rediseño o aclaraciones mayores.**

Nota para la auditoría (A9): el global queda por debajo del rango estimado en el plan
(0,68–0,71) porque el grupo EDR (peso 0,30 del criterio 3) queda en cero al no ofertarse
desalinización; el plan estimaba el criterio 3 en 0,55–0,65 y quedó en 0,354.

# Contexto del proyecto: P2509 — Evaluación de ofertas PTARIT BRINSA (Cajicá)

## Estado actual

- Última tarea completada: **Evaluación de la oferta ERCA** — nuevo libro
  `documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx` generado
  desde la plantilla EV-001 sin modificarla (SHA-256 verificado), con matriz de evidencia,
  scripts reproducibles y auditoría 10/10 PASS (2026-07-29). Resultado: **global 0,6197 (62 %)
  → categoría C, no recomendable sin rediseño** (peor que INCOMIX: 0,6998).
  Además: repo git local inicializado (rama `main`, commit inicial con los 26 archivos;
  `.gitignore` excluye `.obsidian/`).
  **Para ahorrar tokens: cargar primero `memoria/00 - Índice.md` y seguir solo los enlaces
  necesarios, en lugar de releer las extracciones completas.**
- Próxima tarea pendiente: **push a GitHub pendiente** — remoto configurado:
  `origin = https://github.com/Carotero-blip/P2509-Ptarit.git`. Dos intentos fallaron: el
  credential manager de Windows tiene la cuenta INGENDESING (sin permiso sobre el repo de
  Carotero-blip) y el login interactivo se canceló dos veces. Para reintentar: iniciar sesión
  como Carotero-blip en la ventana de Git Credential Manager SIN cancelarla, o generar un PAT
  (Settings → Developer settings → Tokens classic, permiso `repo`) y ejecutar
  `git push -u origin main`. Después: emitir aclaraciones a ERCA (10 desviaciones del EV-002);
  confirmar la TRM usada (3.200 COP/USD, supuesto); verificar vigencia de la oferta ERCA
  (vence ~2026-08-07); extraer la Tabla 2 del pliego (imagen); completar la hoja `6. PFD & P&ID`.
- Fecha de última actualización: 2026-07-29.

## Bases de diseño congeladas

(Datos del pliego P2509-PR-ESP-001 rev 1 — NO revisar sin aprobación de BRINSA/DML)

- Objeto: diseño, fabricación, suministro, montaje, comisionamiento y puesta en marcha de la
  PTARIT de **25 m³/día** para BRINSA, planta km 6 vía Cajicá–Zipaquirá, Cundinamarca.
- Uso del efluente: **reuso como agua de reposición (make-up) de la torre de enfriamiento TG4**,
  enviado al tanque TK-500. No es vertimiento a cuerpo de agua.
- Fuentes de afluente: (1) enjuagues/lavados CIP de la planta PCH (productos de limpieza y
  cuidado del hogar), (2) tanque subterráneo, (3) tanque negro (incluye corriente del foso de la
  planta de hipoclorito, con cloro libre hasta ~100 mg/L a declorar).
- Márgenes de garantía exigidos: **+10 % en caudal** y **+20 % en carga orgánica** del afluente.
- Condiciones del sitio: 2 558 msnm, T promedio 16 °C, HR 67 %, viento máx 14 km/h,
  amenaza sísmica intermedia (NSR-10).
- Energía: acometida a cero metros en tablero del proveedor, **480 VAC / 60 Hz**; control 24 VDC.
  Motores TEFC IE4, clase F, FS 1,15, marcas US Motor/Siemens/WEG, pintura azul RAL 5009.
- Tren de tratamiento prescrito (etapas informativas, Secc. 12.1): pretratamiento
  (trampa de grasas, cribado, homogeneización ≈25 m³, **decloración con bisulfito**),
  fisicoquímico (**DAF** + filtro rotativo/criba), biológico (**MBR aerobio** + desinfección),
  línea de lodos (digestor + deshidratación, autonomía ≥10 h).
- Decloración prescrita en detalle: tanque TD-001 ≥1,5 m³ (HDPE/FRP), agitador 0,37 kW SS316L,
  bomba dosificadora 0,1–5 L/h, lazo ORP (−200 a +500 mV), reducir cloro libre de
  **100 mg/L a <0,1 mg/L (ORP < +50 mV)**, prueba de desempeño de 8 h.
- Redundancias: todas las etapas de bombeo con equipo stand-by; operación automática;
  flujómetros entrada/salida; pH y turbiedad en línea a entrada/salida del DAF.
- Normativa de cumplimiento: Decreto 1076/2015, **Resolución 0631/2015** (sector PCH),
  **Resolución 1256/2021** (reuso) + licencia ambiental. Plan de Gestión de Riesgo de
  Vertimientos obligatorio.
- Normas de ingeniería citadas: API 650, ANSI (bombas/tubería), AISC, AWS D1.1, ASTM, ISA
  (P&ID), IEC/NEC/NEMA/IEEE/NFPA/SAMA, **RETIE** (tableros certificados), NSR-10.
- Obra civil: **excluida del alcance del proveedor** (la ejecuta BRINSA; el proveedor entrega
  ingeniería civil de su tecnología). Se recomienda contenerización.
- Referencia de calidad de agua producto usada en la evaluación DML: **CTI Guideline WTB-148**
  (agua de reposición de torres de enfriamiento).

## Caracterización del afluente (Tabla 1 del pliego, muestreo 25–30/08/2025)

⚠️ La extracción de texto del PDF desalineó las columnas; estos valores son reconstrucción del
analista y deben verificarse contra el PDF antes de usarse en cálculos:

- Acopio PCH3 (promedios 5 días): pH ≈8,4 (rango 7,0–10,9); conductividad ≈6 470 µS/cm;
  cloro ≈8,5 mg/L; DBO₅ = 128 mg/L; DQO = 266 mg/L; SST = 91 mg/L; SDT = 3 260 mg/L;
  sulfatos = 890 mg/L; N total = 26,4 mg/L; N amoniacal = 16,1 mg/L; SAAM = 2,66 mg/L;
  turbiedad = 48 NTU; dureza total = 466 mg/L CaCO₃; coliformes >16 000 NMP/100 mL.
- Aguas subterráneas: pH ≈5; cloruros prom ≈1 512 mg/L; DQO prom ≈466 mg/L.
- Tanque Negro: pH in situ ≈11,5 (muy alcalino); conductividad ≈3 724 µS/cm;
  cloro residual ≈0,81 mg/L; SST ≈21,8 mg/L; DQO ≈2 312 mg/L.

## Decisiones y resultados clave de la evaluación (P2509-PR-EV-001 R0, 2026-07-10)

(Elaboró: L. Londoño / Revisó: C. Otero / Aprobó: H. Rosero — DML)

- Estructura de evaluación: 4 criterios ponderados — Tecnología/Capacidad 0,25; Calidad agua
  producto 0,35; Suministros & Materialidad 0,25; Análisis económico 0,15. Escala ternaria por
  ítem (Cumple = 1 / Parcial = 0,5 / No cumple = 0), SUMPRODUCT de pesos.
- Escala de aceptación: A ≥96 % premium; B 85–95 % aceptable con observaciones;
  **C <85 % no recomendable sin rediseño o aclaraciones mayores**.

### Oferta INCOMIX/ENGENOVO (única evaluada hasta ahora)

- Tren ofertado: tamiz (malla 0,5 mm) → decloración → DAF ECT-05 (5 m³/h, 27,5 m³/día) →
  MBR membranas planas UF FS100 (27 m³/día) → **EDR Q-100X (36 m³/día)**. El EDR es adición
  del oferente para cumplir TDS de reuso (el pliego solo exigía hasta MBR).
- Precio: **USD 537.560 CIF** (MBR 231.540; EDR 181.560; DAF 76.180; decloración 31.440;
  pretratamiento 16.840) vs. referencia DML de USD 385.000 → **39,6 % sobre presupuesto**.
  Ojo: bloques contractualmente obligatorios cotizados como "opcionales".
- Puntajes: Tecnología 0,9500; Calidad agua 0,5625; Suministros 0,6321; Económico 0,7162;
  **GLOBAL = 0,6998 (69,98 %) → categoría C, NO recomendable sin rediseño/aclaraciones**.
- Fallas críticas de calidad de agua vs. CTI WTB-148: DQO <100 (ref. <50), DBO₅ <50 (ref. <25),
  TDS <1 100 (ref. <300–500), N total <40 (ref. <5); sin valores para dureza Ca, alcalinidad,
  sílice, sulfatos ni hierro total.
- Tanque de aireación/MBR: P&ID exige 40 m³, oferta 26 m³ (única deducción en tecnología).
- Materialidad: uso masivo de acero al carbón pintado en zona corrosiva (cercanía a planta de
  hipoclorito); referencia DML: SS316L, FRP viniléster, PVDF, HDPE PE100 SDR17.
- Equipos excluidos de la oferta (transfieren costo/obra civil a BRINSA, riesgo de interfaz):
  analizador de cloro residual, filtro prensa (confusión: figura incluido y excluido a la vez),
  tanque homogeneización, tanque de lodos, tanques pulmón 02/03, tanques de agua tratada,
  rechazo y enjuague de electrodo.
- 10 desviaciones documentadas en la hoja `DESVIACIONES` del Excel (balances de masa/TDS
  faltantes, sin normas ASTM/ASME identificadas, sin garantía de calidad de agua ni de
  funcionalidad de la planta como paquete, sin MTO ni piping class ni listado de válvulas).

### Oferta ERCA S.A.S (COT-697-26, 8-jul-2026) — PENDIENTE DE EVALUAR

- Valor: **COP 931.814.920** (sin IVA, incluye transporte). Ejecución 120 días calendario
  (60 equipos + 30 montaje + 30 comisionamiento). Pago 60 días. Validez de oferta 30 días
  (⚠️ posiblemente vencida: emitida 8-jul-2026).
- Tren ofertado: decloración → cribado fino (tamiz rotativo) → trampa de grasas → DAF (3 m³,
  bomba saturación 1 HP) → bloque MBR de 40 m³ en 4 cámaras (anóxica, pre-aireación con
  aireador sumergible 25 HP, aireación secundaria con difusores burbuja fina, tanque de
  membranas UF externo 18 m³: 13,5 m³ biológico + 4,5 m³ membranas) → digestor aerobio →
  espesador → filtro prensa (4 m², 9 placas 500×500, 6 bar).
- **No incluye EDR ni etapa de remoción de TDS** → misma debilidad que INCOMIX frente a la
  referencia CTI WTB-148 (TDS <300 mg/L) con afluente de SDT ≈3 260 mg/L.
- Inconsistencias detectadas en la oferta ERCA (a elevar como aclaraciones):
  - Efluente de salida prometido (Tabla 3) copia valores incompatibles: alcalinidad 0,5–2,8 mg/L
    CaCO₃ con pH 7,5–8,3 es químicamente inviable; conductividad de salida 538–1 560 µS/cm
    implica remoción de sales que el tren propuesto no logra.
  - Dice "reactor anaerobio" en Tabla 10 siendo el MBR aerobio; texto genérico de MBR
    (microfiltración vs. ultrafiltración, cassettes vs. tanque externo) contradictorio.
  - Trampa de grasas de solo 2 m³ para 25 m³/día (TRH ≈1,9 h a flujo continuo, aceptable pero
    justo); soplador de solo 1,5 kW/130 m³·h para un MBR de 40 m³ (bajo; verificar contra
    aireador de 25 HP: esquema de aireación redundante/confuso).
  - Valores de referencia del efluente (Tabla 3) no citan Res. 0631/2015 ni CTI WTB-148.
- Garantías ERCA: FAT/SAT, dossier de calidad en español, acompañamiento 24/7 el primer mes,
  capacitación 15 días, acta de entrega sujeta a cumplimiento de parámetros de vertimiento/reuso.

## Archivos clave y su propósito

Estructura del proyecto (2026-07-29): `documentos/` (originales), `informes/` (entregables),
`memoria/` (bóveda Obsidian), `task/` (extracciones y trabajo en curso), raíz (`AGENTS.md`,
`contexto.md`).

- `documentos/01_pliego/P2509-PR-ESP-001 rev 1.pdf` — Pliego de condiciones / términos de
  referencia de BRINSA (DML como ingeniería: C. Otero, H. Rosero, R. Montalvo). Fuente de las
  bases de diseño.
- `documentos/02_ofertas/ERCA COT-697-26.pdf` — Oferta técnico-económica de ERCA S.A.S (17 pp.).
  Pendiente de evaluar en el libro de evaluación.
- `documentos/03_evaluacion/P2509-PR-EV-001-R0i- Evaluacion Ofertas PTART.xlsx` — Libro de
  evaluación DML. Hojas:
  `0. RESUMEN` (ponderaciones y puntaje global), `DESVIACIONES` (10 observaciones),
  `1. TECNOLOGIACAPACIDAD PLANTA`, `2. CALIDAD AGUA P_TERM` (16 parámetros vs. CTI WTB-148),
  `3. SUMINISTROS & MATERIALIDAD` (67 ítems), `4. ANALISIS ECONOMICO`, `5. SUMINISTROS BRINSA`,
  `6. PFD & P&ID` (vacía), `EXW a DAP` y `Sistema Filtraccion` (ocultas).
- `documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx` — **Nueva
  evaluación de la oferta ERCA** (2026-07-29), misma estructura/fórmulas que EV-001 (verificado
  celda a celda). Global 0,6197 → categoría C. Soporte: `task/matriz_evaluacion_erca.md`,
  `task/build_eval_erca.py`, `task/audit_eval_erca.py`, `task/auditoria_P2509-PR-EV-002.md`,
  `task/todo.md` (plan + Revisión), `task/EV001_sha256_prev.txt`.
- `informes/informecontenido.md` — Informe técnico del proyecto (rev 0): objetivo, alcance,
  bases de diseño, metodología de evaluación, resultados INCOMIX, revisión preliminar ERCA,
  discusión, conclusiones y referencias (formato AGENTS.md, sin viñetas).
- `memoria/` — **bóveda Obsidian de trabajo** (notas enlazadas con `[[wikilinks]]`). Entrada:
  `memoria/00 - Índice.md`. Notas: proyecto (hub), bases de diseño, caracterización afluente,
  pliego, evaluación Excel, oferta INCOMIX, oferta ERCA, preguntas abiertas.
- `task/extract/ERCA.txt` y `task/extract/ESP.txt` — extracciones de texto (pdftotext -layout,
  UTF-8) de los dos PDF, para consulta rápida sin releer el PDF.
- `AGENTS.md` — rol, fases de trabajo y estándares de entregables del consultor (DML).

## Preguntas abiertas / bloqueos

- [ ] **Tabla 2 del pliego (calidad de efluente requerido) está vacía en la extracción** —
  probablemente es imagen en el PDF. Extraerla (OCR o lectura visual) o pedirla a BRINSA; sin
  ella no hay garantías de proceso exigibles numéricamente.
- [ ] Pliego con campos "XX"/"DEFINIR BRINSA": tiempo de ejecución (Secc. 24), garantías
  (Secc. 26), impuestos, adjudicación, fecha de visita obligatoria y entrega de ofertas.
- [ ] Inconsistencia dimensional en TD-001 del pliego: 15 min de retención a "1 m³/día" daría
  0,01 m³, no 1,5 m³ útiles — el caudal de la corriente de hipoclorito es probablemente 1 m³/h.
- [ ] Verificar alineación de columnas de la Tabla 1 del pliego contra el PDF original antes de
  congelar la caracterización del afluente.
- [x] ~~Evaluar la oferta ERCA~~ → hecho: **EV-002 R0** (2026-07-29), global 0,6197 → categoría
  C. Pendientes derivados: confirmar TRM 3.200 COP/USD (supuesto del evaluador) y verificar
  vigencia de la oferta (30 días desde 8-jul-2026 → vence ~7-ago-2026).
- [ ] Hoja `6. PFD & P&ID` del Excel vacía: verificación PFD vs. P&ID pendiente.
- [ ] Diagrama de flujo P2509-PR-PL-001 Rev 3 citado en el pliego pero no incluido en la carpeta.

## Comandos / workflows útiles

- **Memoria Obsidian**: abrir la carpeta del proyecto como bóveda en Obsidian (o leer las notas
  directamente). Flujo de ahorro de tokens: `memoria/00 - Índice.md` → nota del tema → extracción
  en `task/extract/` solo si la nota no basta. Al cerrar sesión: actualizar la nota afectada y
  `contexto.md`.
- Extracción de PDF a texto (Git Bash, pdftotext disponible en /mingw64/bin):
  `pdftotext -enc UTF-8 -layout "archivo.pdf" salida.txt` (sin `-enc UTF-8` el archivo no es
  legible como UTF-8; las tablas quedan parcialmente desalineadas).
- Python disponible: `/c/Python314/python` con **openpyxl** instalado (sin fitz ni pdfplumber).
  Para leer el Excel: `openpyxl.load_workbook(ruta, data_only=True)` (valores) y
  `data_only=False` (fórmulas vivas).

# build_eval_erca.py — Genera P2509-PR-EV-002 R0 (evaluación oferta ERCA) desde la plantilla EV-001.
# NUNCA modifica la plantilla: la abre en memoria y guarda en una ruta nueva.
# Datos: task/matriz_evaluacion_erca.md (fuente única de marcas y evidencia).
import hashlib
import datetime
import openpyxl

TEMPLATE = r'documentos/03_evaluacion/P2509-PR-EV-001-R0i- Evaluacion Ofertas PTART.xlsx'
OUTPUT = r'documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx'
assert TEMPLATE != OUTPUT

def sha256(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

hash_antes = sha256(TEMPLATE)
wb = openpyxl.load_workbook(TEMPLATE, data_only=False)

# --- Capturar las cadenas exactas de marca desde la plantilla (glifo mojibake incluido) ---
ws1 = wb['1. TECNOLOGIACAPACIDAD PLANTA']
ws2 = wb['2. CALIDAD AGUA P_TERM']
ws3 = wb['3. SUMINISTROS & MATERIALIDAD']
ws4 = wb['4. ANALISIS ECONOMICO']
wsD = wb['DESVIACIONES']
wsR = wb['0. RESUMEN']

CUMPLE = ws1['G3'].value      # '☑ Cumple'
PARCIAL = ws1['G11'].value    # '⚠️ Parcial'
NOCUMPLE = ws2['G4'].value    # cadena exacta de "No cumple" de la plantilla
assert CUMPLE and PARCIAL and NOCUMPLE, 'No se pudieron capturar las cadenas de marca'
M = {'C': CUMPLE, 'P': PARCIAL, 'N': NOCUMPLE}

# --- Carátulas: nuevo código y fecha en RESUMEN y DESVIACIONES ---
for ws in (wsR, wsD):
    for row in ws.iter_rows(min_row=1, max_row=8, max_col=18):
        for c in row:
            if isinstance(c.value, str) and 'P2509-PR-EV-001' in c.value:
                c.value = c.value.replace('P2509-PR-EV-001', 'P2509-PR-EV-002')
            elif isinstance(c.value, datetime.datetime):
                c.value = datetime.datetime(2026, 7, 29)

# --- Hoja 1: Tecnología y capacidad ---
ws1['F2'] = ' Oferta ERCA'
ws1['F3'] = ('1.\tDecloración Química (bisulfito, lazo ORP/pH)\n2.\tCribado fino (tamiz rotativo)\n'
             '3.\tTrampa de grasas\n4.\tFlotación por Aire Disuelto (DAF, 3 m³)\n'
             '5.\tBiorreactor de Membranas MBR (bloque 40 m³, 4 cámaras)\n'
             '6.\tLínea de lodos (digestor + espesador + filtro prensa)\n'
             'SIN etapa de desalinización (EDR/OI) y SIN tanque de desinfección')
ws1['F5'] = 'Capacidad según Oferta ERCA'
h1 = [
    # fila, valor oferta (F), marca (G)
    (6, 'Celda DAF 3 m³, bomba saturación multifase 1 HP (1,3 m³/h); planta 25 m³/día', 'C'),
    (7, 'Bloque biológico modular de 40 m³ en 4 cámaras; tanque de membranas UF 18 m³', 'C'),
    (8, '30 m³ (tanque vertical FRP de recepción/almacenamiento, bombeo dúplex)', 'C'),
    (9, 'NO OFERTADO — sin tanque pulmón primario de 10 m³', 'N'),
    (10, 'TRH 15 min declarado; volumen no especificado; tanque complementario sin datos', 'P'),
    (11, '40 m³ (bloque de 4 cámaras: anóxica + pre-aireación + aireación sec. + membranas 18 m³)', 'C'),
    (12, 'Bombas centrífugas norma ANSI, motores IE4 (caudal no declarado)', 'P'),
    (13, 'N/A - Bomba por fuera del límite de batería', 'C'),
    (14, '"Bomba de cavidad progresiva o diafragma" — tipo ambiguo, sin caudal/presión', 'P'),
    (15, 'Bomba de succión por vacío (caudal no declarado)', 'P'),
]
for fila, valor, marca in h1:
    ws1.cell(row=fila, column=6).value = valor
    ws1.cell(row=fila, column=7).value = M[marca]
ws1['G3'] = M['P']

# --- Hoja 2: Calidad de agua producto ---
ws2['E2'] = 'Valor en la Salida del Tratamiento ERCA'
h2 = [
    (3, '7,5 – 8,3', 'C', 'pH dentro del rango neutro ideal para la torre.'),
    (4, 'No indica ¿?', 'P', 'Sin valor garantizado de DQO. Una DQO alta "secuestra" el cloro y exige mayor dosificación de biocida.'),
    (5, 'No indica ¿?', 'P', 'Sin valor garantizado de DBO₅; materia orgánica residual promueve biopelículas en la torre.'),
    (6, 'No indica ¿?', 'P', 'Sin valor garantizado pese a trampa de grasas + DAF; >1 mg/L contamina superficies de intercambio.'),
    (7, 'No indica ¿?', 'P', 'Sin valor garantizado de sólidos sedimentables.'),
    (8, 'Conductividad 538,4 – 1.560 µS/cm (≈ TDS 350 – 1.000 mg/L)', 'N',
        'Supera el límite de TDS para make-up de torre. Inalcanzable sin etapa de desalinización: el afluente tiene SDT ≈ 3.260 mg/L. Incrustación y corrosión galvánica esperables.'),
    (9, '3,1 – 13,1 mg/L', 'N', 'El valor máximo garantizado (13,1 mg/L) supera el límite de 10 mg/L; el MBR debiera entregar < 1 mg/L: dato inconsistente con la tecnología ofertada.'),
    (10, 'No indica ¿?', 'P', 'Crítico: efluente de planta de detergentes (SAAM afluente 2,66 mg/L); tensoactivos generan espuma y arrastre en la torre.'),
    (11, '209,1 – 477,9 mg/L', 'N', 'Cloruros muy superiores al límite de 50 mg/L: riesgo severo de corrosión picante en aceros inoxidables de la torre.'),
    (12, 'No indica ¿?', 'P', 'Sin valor de N total (afluente 26,4 mg/L); el nitrógeno es nutriente para biopelículas.'),
    (13, 'No indica en Tabla 3 (proceso promete < 0,1 mg/L tras decloración)', 'P',
         'La promesa de proceso (ORP < +50 mV) no figura como garantía de salida en la Tabla 3 de la oferta.'),
    (14, '19,1 – 43,2 mg/L CaCO₃ (dureza total)', 'C', 'Dureza total dentro del límite de 50 mg/L.'),
    (15, '0,5 – 2,8 mg/L CaCO₃', 'P',
         'Dato químicamente inviable: con pH 7,5–8,3 la alcalinidad no puede ser 0,5–2,8 mg/L CaCO₃. Valor no creíble; exigir recalculo.'),
    (16, 'No indica ¿?', 'P', 'Sin valor de sílice; limita los ciclos de concentración de la torre.'),
    (17, 'No indica ¿?', 'P', 'Sin valor de sulfatos de salida (afluente 890 mg/L); riesgo de incrustación de CaSO₄.'),
    (18, 'No indica (reporta "metales pesados" agregados 6,8 – 55,1 µg/L)', 'P',
         'Sin desagregación por metal; el hierro favorece deposición y crecimiento de Legionella.'),
]
for fila, valor, marca, comentario in h2:
    ws2.cell(row=fila, column=5).value = valor
    ws2.cell(row=fila, column=7).value = M[marca]
    ws2.cell(row=fila, column=9).value = comentario

# --- Hoja 3: Suministros y materialidad (67 ítems) ---
ws3['H2'] = 'Descripcion Alcance -ERCA'
ws3['J2'] = 'Material / Especificacion  Oferta ERCA'
h3 = [
    # fila, alcance(H), marca alcance(I), material(J), marca material(K), observación DML(N)
    (3, 'Tamiz rotativo automático para cribado fino, con recolección de residuos', 'C',
        'Acero inoxidable (grado no especificado)', 'P',
        'Indicar grado (ref. SS316L), norma ASTM y acabado superficial.'),
    (4, 'Tanque de decloración, TRH 15 min + tanque complementario de amortiguación', 'C',
        'FRP o PEAD (alternativas sin definir)', 'P',
        'Definir material único, tipo de resina, espesor, barrera química y norma de fabricación.'),
    (5, 'Dosificación de bisulfito descrita; tanque de preparación no explícito', 'P',
        'No especificado', 'N', 'Debe garantizar resistencia al bisulfito y sulfatos.'),
    (6, 'No descrito (solo agitador del tanque de reacción)', 'P', 'No especificado', 'N',
        'No se especifica material del eje ni del impulsor.'),
    (7, 'Agitador mecánico de eje vertical para mezcla rápida', 'C',
        'Acero inoxidable (grado no especificado)', 'P',
        'El pliego exige SS316L en eje e hélice (TD-001, 0,37 kW, velocidad variable).'),
    (8, 'Bomba dosificadora de bisulfito de membrana, lazo cerrado ORP', 'C',
        'Diafragma PTFE, bolas cerámicas', 'C',
        'Compatible químicamente. Marca no homologada: el pliego exige Milton Roy; verificar rango 0,1–5 L/h.'),
    (9, 'NO DESCRITO - SIN INFORMACION', 'N', 'No especificado', 'N', 'Recomendado PVDF para hipoclorito/bisulfito.'),
    (10, 'NO DESCRITO - SIN INFORMACION', 'N', 'No especificado', 'N', 'Compatibilidad química indispensable (PVC-U/PVDF).'),
    (11, 'Sensores ORP y pH en línea; SIN analizador de cloro residual', 'P', 'No especificado', 'N',
         'El pliego exige medición/control de cloro en el efluente de salida (§12.1.G).'),
    (12, 'Sensores ORP + pH con controlador (hold, calibración automática, display)', 'C',
        'No especificado', 'N', 'Especificar partes húmedas (ref. SS316L) y salidas 4–20 mA HART.'),
    (13, 'Tablero eléctrico general de fuerza y control (único para la planta)', 'P',
        'Cofre metálico lámina cold-rolled', 'N',
        'El pliego exige tableros plásticos con certificado RETIE, aptos para intemperie.'),
    (14, 'Tanque de homogeneización 25 m³ con agitador vertical, aireación y dosificación de pH', 'C',
        'FRP (resina no especificada)', 'P', 'Indicar tipo de resina (ref. viniléster), espesor y norma.'),
    (15, 'DAF: 1 unidad, 3 m³, control de nivel, rasqueta y tolva, 3 bombas dosificadoras, controlador pH', 'C',
        'FRP (resina no especificada)', 'P', 'Verificar carga superficial y TRH a 25 m³/día; indicar resina y norma.'),
    (16, 'Celda de flotación con inyección de aire presurizado y raspado superficial', 'C',
        'FRP (resina no especificada)', 'P', 'Mismo criterio de especificación de FRP.'),
    (17, 'Dosificación de coagulante y floculante "en línea"; sin vaso de reacción', 'P',
        'No especificado', 'N', 'Sin vaso de reacción la coagulación en línea exige validar tiempo de mezcla.'),
    (18, 'Bombeo industrial dúplex alternado desde tanque de recepción', 'C',
        'No especificado', 'N', 'Especificar material (cloruros > 1.700 mg/L: ref. SS316L/Duplex 2205), caudal y curva.'),
    (19, 'Bombas dosificadoras dedicadas para neutralización y control de pH', 'C',
        'Diafragma PTFE (dosificadora genérica)', 'P', 'Confirmar cabezal PVDF/PP-H para ácido/álcali.'),
    (20, 'Bomba dosificadora de coagulante (1 de 3 dosificadoras del DAF)', 'C',
        'Diafragma PTFE (dosificadora genérica)', 'P', 'Confirmar compatibilidad con coagulante (PAC/ferrico).'),
    (21, 'Bomba dosificadora de floculante (1 de 3 dosificadoras del DAF)', 'C',
        'Diafragma PTFE (dosificadora genérica)', 'P', 'Confirmar compatibilidad con polielectrolito.'),
    (22, 'NO OFERTADO', 'N', 'No especificado', 'N', 'Dosificación en línea sin tanque de preparación de coagulante.'),
    (23, 'Digestor aerobio de lodos + tanque espesador por gravedad, autonomía ≥10 h', 'C',
        'FRP (resina no especificada)', 'P', 'Cumple autonomía del pliego; indicar resina y norma.'),
    (24, 'Transferencia DAF→MBR no descrita ("el agua clarificada entra al tren biológico")', 'P',
        'No especificado', 'N', 'Definir bombeo de clarificado o alimentación por gravedad.'),
    (25, '"Bomba de cavidad progresiva o diafragma" para alimentar el filtro prensa', 'P',
        'No especificado', 'N', 'Tipo ambiguo; definir tecnología, caudal y presión (ref. 3 m³/h @ 4 bar).'),
    (26, 'NO OFERTADO', 'N', 'No especificado', 'N',
         'El MBR no requiere filtro de arena; formalizar la exclusión en la oferta.'),
    (27, 'NO OFERTADO', 'N', 'No especificado', 'N', 'Sin tanque de agua clarificada intermedia.'),
    (28, 'NO OFERTADO (dosificación en línea)', 'N', 'No especificado', 'N', 'Sin tanque de preparación de floculante.'),
    (29, 'NO OFERTADO', 'N', 'No especificado', 'N', 'Sin filtro-colador de protección en línea.'),
    (30, 'Tablero eléctrico general de fuerza y control (único para la planta)', 'P',
        'Cofre metálico lámina cold-rolled', 'N', 'Pliego: tableros plásticos RETIE.'),
    (31, 'NO ESPECIFICADA', 'N', 'No especificado', 'N', 'Definir válvula de nivel, empaques y tornillería (atmósfera corrosiva).'),
    (32, 'NO MENCIONADO', 'N', 'No especificado', 'N', 'Definir skid o bases de montaje de equipos.'),
    (33, 'NO ESPECIFICADAS', 'N', 'No especificado', 'N', 'Sin listado de válvulas del DAF (tipo, cuerpo, asiento, clase).'),
    (34, 'NO ESPECIFICADAS', 'N', 'No especificado', 'N', 'Sin piping class (ref. PVC Sch 40/80 del pliego).'),
    (35, 'NO MENCIONADA', 'N', 'No especificado', 'N', 'Sin bomba de drenaje/achique declarada.'),
    (36, 'Filtro prensa 4 m², 9 placas 500×500×50, torta 30 mm, 6 bar, hidráulico 2,2 kW, control IP56', 'C',
        'Estructura Q345; placas PP reforzado; tela 550×550', 'P',
        'Placas PP acordes a la referencia; estructura en acero al carbón (ref. SS304). Equipo 380 V/50 Hz vs. sitio 480 V/60 Hz: confirmar motor y transformación.'),
    (37, 'Bloque biológico 40 m³ en 4 cámaras (anóxica, pre-aireación 25 HP, aireación secundaria, membranas)', 'C',
        'FRP (resina no especificada)', 'P',
        'Texto de oferta contradictorio ("reactor anaerobio"); indicar norma de fabricación del tanque.'),
    (38, 'Cassettes de membranas UF de fibra hueca (1–5 por tanque), extracción por succión', 'C',
        'Polímero de membrana no especificado', 'N',
        'Indicar material de membrana (ref. PVDF), fabricante, área y flujo de diseño.'),
    (39, 'Bombas centrífugas norma ANSI con motores IE4 (alimentación de proceso)', 'P',
        'No especificado', 'N', 'Sin caudal ni material; pliego homologa Goulds/Sulzer/Flowserve con impulsor inoxidable.'),
    (40, 'Difusores de burbuja fina de disco 9", 2,5–5 SCFM, conexión ¾" NPT', 'C',
        'Membrana EPDM intercambiable (>10.155 micro-orificios), cuerpo PP', 'C',
        'Acorde a la referencia EPDM.'),
    (41, 'Soplador 130 m³/h, 40 kPa, 1,5 kW, 220/440 V 60 Hz', 'C',
        'No especificado', 'N',
        'Capacidad a verificar: demanda de aire del bloque de 40 m³ y coexistencia con aireador sumergible de 25 HP.'),
    (42, 'Bomba de succión por vacío para extracción de permeado', 'C',
        'No especificado', 'N', 'Especificar material (ref. SS316L), caudal y régimen de succión/relajado.'),
    (43, 'NO OFERTADO', 'N', 'No especificado', 'N', 'Sin tanque CIP del MBR: la limpieza química de membranas es indispensable.'),
    (44, 'NO OFERTADA', 'N', 'No especificado', 'N', 'Sin bomba de hipoclorito para CIP de membranas (ref. PVDF).'),
    (45, 'NO OFERTADA', 'N', 'No especificado', 'N', 'Sin bomba de producto de limpieza CIP.'),
    (46, 'Instrumentación general de planta (nivel, ORP, pH); nada específico del MBR', 'P',
        'No especificado', 'N', 'Definir instrumentación MBR: presión transmembrana, flujo de permeado, nivel.'),
    (47, 'Escalera y plataforma de acceso al reactor', 'C', 'No especificado', 'N',
         'Especificar material y cumplimiento de seguridad (trabajo en alturas > 1,5 m).'),
    (48, 'Tablero eléctrico general de fuerza y control (único para la planta)', 'P',
        'Cofre metálico lámina cold-rolled', 'N', 'Pliego: tableros plásticos RETIE; PLC con Modbus TCP/IP.'),
    (49, 'NO OFERTADO', 'N', 'No especificado', 'N', 'Sin tanque pulmón 02 a la entrada del MBR (riesgo de interfaz).'),
    (50, 'NO ESPECIFICADAS', 'N', 'No especificado', 'N', 'Sin válvulas/empaques/tornillería del MBR (ref. HDPE PE100 SDR17).'),
    (51, 'NO ESPECIFICADAS', 'N', 'No especificado', 'N', 'Sin tuberías de interconexión del MBR (ref. HDPE PE100 SDR17).'),
]
# Filas 52-67: grupo EDR — ERCA no ofrece desalinización
for fila in range(52, 68):
    h3.append((fila, 'NO OFERTADO — la oferta no incluye etapa de desalinización (EDR/OI)', 'N',
               'No aplica — no ofertado', 'N',
               'Sin desalinización la meta de reuso (TDS < 300 mg/L) no es alcanzable (desviación N.° 1).'))
h3 += [
    (68, 'Montaje, precomisionamiento, comisionamiento, sintonización, acompañamiento 24/7 el primer mes y capacitación (15 días)', 'C',
        'N/A', 'C', 'Acorde al pliego; costos por retrasos ajenos se cargan al cliente (cláusula 11).'),
    (69, 'Ingeniería de detalle previa a fabricación, para revisión y aprobación del cliente', 'C',
        'N/A', 'C', 'Incluye ingeniería civil para que BRINSA ejecute las obras (exclusión de alcance).'),
]
assert len(h3) == 67, f'Se esperaban 67 ítems, hay {len(h3)}'
for fila, alc, ma, mat, mm, obs in h3:
    ws3.cell(row=fila, column=8).value = alc
    ws3.cell(row=fila, column=9).value = M[ma]
    ws3.cell(row=fila, column=10).value = mat
    ws3.cell(row=fila, column=11).value = M[mm]
    ws3.cell(row=fila, column=14).value = obs

# --- Hoja 4: Análisis económico ---
ws4['A4'] = '1. Sistema completo PTARI (ítem único ERCA, sin desagregación)'
ws4['B4'] = 'Incluido (ítem único)'
ws4['C4'] = 'Diseño, construcción, suministro, montaje, comisionamiento y puesta en marcha PTARI 25 m³/día'
ws4['E4'] = 291192.16  # COP 931.814.920 / TRM 3.200 = 291.192,1625
ws4['H4'] = ('Precio de ítem único (COP 931.814.920, sin IVA, con transporte). Conversión con TRM 3.200 COP/USD '
             'definida por el evaluador. El oferente NO desagrega por sistemas (desviación N.° 3).')
modulos = [
    (5, '2. Etapa de Pretratamiento (Tamiz)', 'Tamiz rotativo automático en acero inoxidable'),
    (6, '3. Sistema de Decloración', 'Tanque FRP/PEAD, agitador, dosificación bisulfito, ORP/pH'),
    (7, '4. Sistema de Tratamiento Biológico (MBR)', 'Bloque 40 m³, 4 cámaras, membranas UF externas'),
    (8, '5. Sistema de Desalinización (EDR/OI)', 'NO OFERTADO — sin etapa de remoción de TDS'),
]
for fila, nombre, espec in modulos:
    ws4.cell(row=fila, column=1).value = nombre
    ws4.cell(row=fila, column=2).value = 'No desagregado'
    ws4.cell(row=fila, column=3).value = espec
    ws4.cell(row=fila, column=5).value = 0
    ws4.cell(row=fila, column=8).value = 'Incluido en el ítem único: el oferente no presenta desagregación de precio.'
ws4['A9'] = 'INVERSIÓN TOTAL (COP 931.814.920 / TRM 3.200 COP/USD)'
ws4['H9'] = ('TRM 3.200 COP/USD = supuesto del evaluador (sensibilidad: a 4.200 COP/USD → USD 221.860). '
             'Faltan OPEX anual, repuestos 2 años y consumibles exigidos por ESP §20.')
ws4['H11'] = ('Puntaje > 1: el precio convertido es inferior a la referencia. Se conserva la fórmula de la '
              'plantilla (sin cota superior); recomendado acotar a 1,0 en una próxima revisión de metodología.')

# --- DESVIACIONES ---
desv = [
    (1, 'TECNOLOGIA',
     'Sin etapa de remoción de TDS (ni EDR ni ósmosis inversa): la conductividad de salida prometida '
     '(538–1.560 µS/cm) es inalcanzable con el tren ofertado frente a un afluente de SDT ≈ 3.260 mg/L y '
     'cloruros > 1.500 mg/L. La meta de reuso como make-up de torre (CTI WTB-148) no es garantizable.',
     'La desalinización no es exigida explícitamente por el pliego (§12.1 llega hasta MBR + desinfección), '
     'pero la referencia de diseño DML la incluye por ser imprescindible para la calidad de reuso; se mantiene '
     'la ponderación de la plantilla por consistencia con EV-001.'),
    (2, 'CALIDAD DEL AGUA SALIDA',
     'La Tabla 3 de la oferta es químicamente inviable (alcalinidad 0,5–2,8 mg/L CaCO₃ con pH 7,5–8,3) y no '
     'garantiza DQO, DBO₅, TDS, N total, tensoactivos, cloro residual, sílice, sulfatos ni hierro. '
     'Cloruros (209,1–477,9 mg/L vs. < 50) y SST máximo (13,1 mg/L vs. < 10) superan la referencia de torres.',
     None),
    (3, 'ALCANCE / ECONOMIA',
     'Precio en ítem único sin desagregación por sistemas; faltan costos de operación anual, refaccionamiento '
     'para 2 años y consumibles, exigidos por el pliego (§20). La conversión COP→USD usa TRM 3.200 COP/USD '
     'definida por el evaluador.', None),
    (4, 'TECNOLOGIA',
     'Texto del MBR contradictorio: se denomina "reactor anaerobio" siendo aerobio; se mezclan microfiltración '
     'y ultrafiltración y las configuraciones de cassette y de tanque externo. Evidencia de texto de catálogo '
     'no adaptado al proyecto.', None),
    (5, 'TECNOLOGIA',
     'Esquema de aireación inconsistente: aireador mecánico sumergible de 25 HP coexistiendo con un soplador '
     'de 1,5 kW (130 m³/h) para un bloque biológico de 40 m³. Falta balance de oxígeno y justificación de la '
     'redundancia.', None),
    (6, 'ELECTRICA',
     'Discordancias eléctricas: acometida citada a 460 VAC (el pliego especifica 480 VAC); filtro prensa a '
     '380 V/50 Hz (el sitio opera a 60 Hz); tablero metálico cold-rolled (el pliego exige tableros plásticos '
     'con certificado RETIE).', None),
    (7, 'BASES DE DISEÑO',
     'Las condiciones del sitio declaradas por el oferente (2.605 msnm, 14 °C, HR 78 %) difieren de las del '
     'pliego (2.558 msnm, 16 °C, HR 67 %): bases probablemente copiadas de otra fuente.', None),
    (8, 'ALCANCE / LIMITES DE BATERIA',
     'Sin tanque de desinfección final (ESP §12.1.C) ni analizador de cloro residual en el efluente '
     '(ESP §12.1.G). Tampoco oferta: tanque pulmón primario TK-302 (10 m³), tanques de coagulante/floculante/'
     'clarificado, filtro-colador de línea, skid de montaje, ni sistema CIP del MBR (tanque y bombas).', None),
    (9, 'NORMAS / DOCUMENTOS',
     'No se citan normas de fabricación (ASTM, ASME, AWWA, ISO o EN). Faltan: datasheets, balance de masa y '
     'energía, PFD/P&ID, narrativa de proceso, MTO con materiales, listado de válvulas, piping class, lista de '
     'instrumentos, layout y costos hora/hombre (ESP §20).', None),
    (10, 'GARANTIAS',
     'Sin garantía contractual de calidad de agua tratada para los parámetros del TR ni de funcionalidad de la '
     'planta como unidad paquete; la aceptación se sujeta genéricamente a "licencias y normativas de '
     'vertimientos y reuso" sin tabla numérica. Validez de la oferta: 30 días desde el 2026-07-08 '
     '(vence ≈ 2026-08-07) — verificar vigencia antes de adjudicar.', None),
]
for i, (num, criterio, texto, comentario) in enumerate(desv):
    fila = 9 + i
    wsD.cell(row=fila, column=2).value = num
    wsD.cell(row=fila, column=3).value = criterio
    wsD.cell(row=fila, column=4).value = texto
    wsD.cell(row=fila, column=9).value = comentario

# --- Limpiar comentarios/notas heredados (contienen texto de la oferta INCOMIX) ---
n_comments = 0
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.comment is not None:
                c.comment = None
                n_comments += 1

wb.save(OUTPUT)
hash_despues = sha256(TEMPLATE)
print(f'Comentarios eliminados: {n_comments}')
print(f'Hash plantilla antes:   {hash_antes}')
print(f'Hash plantilla después: {hash_despues}')
print('Plantilla intacta:', hash_antes == hash_despues)
print('Nuevo archivo:', OUTPUT)

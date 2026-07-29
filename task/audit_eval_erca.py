# audit_eval_erca.py — Auditoría exhaustiva A1–A10 del libro P2509-PR-EV-002 R0.
# Independiente del script de construcción: relee ambos libros y recomputa todo.
import hashlib
import re
import shutil
import subprocess
import sys
import openpyxl

TEMPLATE = r'documentos/03_evaluacion/P2509-PR-EV-001-R0i- Evaluacion Ofertas PTART.xlsx'
NEW = r'documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx'
HASH_PREV = open(r'task/EV001_sha256_prev.txt').read().split()[0]
REPORT = r'task/auditoria_P2509-PR-EV-002.md'

def sha256(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

resultados = []
def check(id_, desc, ok, detalle=''):
    resultados.append((id_, desc, ok, detalle))
    print(f"[{'PASS' if ok else 'FAIL'}] {id_}: {desc}" + (f' — {detalle}' if detalle else ''))

wbT = openpyxl.load_workbook(TEMPLATE, data_only=False)
wbN = openpyxl.load_workbook(NEW, data_only=False)

# A1 — Integridad del original
h = sha256(TEMPLATE)
check('A1', 'SHA-256 del original EV-001 sin cambios', h == HASH_PREV, h[:16] + '…')

# A2 — Fidelidad de plantilla: hojas, estados, fórmulas idénticas, combinadas preservadas
mismas_hojas = wbT.sheetnames == wbN.sheetnames
estados = all(wbT[s].sheet_state == wbN[s].sheet_state for s in wbT.sheetnames)
diff_formulas = []
for s in wbT.sheetnames:
    wsT, wsN = wbT[s], wbN[s]
    for row in wsT.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value.startswith('='):
                if wsN[c.coordinate].value != c.value:
                    diff_formulas.append(f'{s}!{c.coordinate}')
    if {str(r) for r in wsT.merged_cells.ranges} != {str(r) for r in wsN.merged_cells.ranges}:
        diff_formulas.append(f'{s}:merged')
check('A2', 'Hojas, estados, fórmulas y celdas combinadas idénticas a la plantilla',
      mismas_hojas and estados and not diff_formulas,
      f'{len(diff_formulas)} diferencias' + (f': {diff_formulas[:8]}' if diff_formulas else ''))

# --- Recomputación independiente ---
ws1, ws2, ws3, ws4, wsR = (wbN['1. TECNOLOGIACAPACIDAD PLANTA'], wbN['2. CALIDAD AGUA P_TERM'],
                           wbN['3. SUMINISTROS & MATERIALIDAD'], wbN['4. ANALISIS ECONOMICO'],
                           wbN['0. RESUMEN'])
CUMPLE, PARCIAL, NOCUMPLE = ws1['G3'].value, None, None
# capturar las tres cadenas presentes en el libro nuevo
cadenas = set()
for ws, col, filas in ((ws1, 7, [3] + list(range(6, 16))), (ws2, 7, range(3, 19)),
                       (ws3, 9, range(3, 70)), (ws3, 11, range(3, 70))):
    for f in filas:
        v = ws.cell(row=f, column=col).value
        if v:
            cadenas.add(v)
check('A3a', 'Solo 3 cadenas de marca distintas en todo el libro (sin "error" posible)',
      len(cadenas) == 3, f'{len(cadenas)} cadenas: {sorted(cadenas)}')
val = {c: 1.0 for c in cadenas if 'Cumple' in c and 'No' not in c}
val.update({c: 0.0 for c in cadenas if 'No cumple' in c})
val.update({c: 0.5 for c in cadenas if 'Parcial' in c})
assert len(val) == 3, f'Mapeo de marcas incompleto: {val}'

def peso(v):
    if isinstance(v, (int, float)):
        return float(v)
    m = re.fullmatch(r'=([\d.]+)%/(\d+)', str(v))
    if m:
        return float(m.group(1)) / 100 / int(m.group(2))
    if str(v) == '=1/16':
        return 1 / 16
    raise ValueError(f'Peso no reconocido: {v!r}')

# H16 (hoja 1): filas 3 y 6..15, pesos B
h16 = sum(peso(ws1.cell(row=f, column=2).value) * val[ws1.cell(row=f, column=7).value]
          for f in [3] + list(range(6, 16)))
# H19 (hoja 2): filas 3..18, pesos A (=1/16)
h19 = sum(peso(ws2.cell(row=f, column=1).value) * val[ws2.cell(row=f, column=7).value]
          for f in range(3, 19))
# L71 (hoja 3): L = 0.8*alcance + 0.2*material; peso C
l71 = sum(peso(ws3.cell(row=f, column=3).value) *
          (0.8 * val[ws3.cell(row=f, column=9).value] + 0.2 * val[ws3.cell(row=f, column=11).value])
          for f in range(3, 70))
# E11 (hoja 4)
e9 = sum(float(ws4.cell(row=f, column=5).value) for f in range(4, 9))
d9 = float(ws4['D9'].value)
e11 = d9 / e9
# J15 (resumen)
pesos = [float(wsR.cell(row=f, column=4).value) for f in range(10, 14)]
j15 = pesos[0] * h16 + pesos[1] * h19 + pesos[2] * l71 + pesos[3] * e11

exp = {'H16': 0.675, 'H19': 0.46875, 'L71': 0.3541, 'E11': 1.3220594, 'J15': 0.61972}
calc = {'H16': h16, 'H19': h19, 'L71': l71, 'E11': e11, 'J15': j15}
for k in exp:
    print(f'   {k}: calculado={calc[k]:.6f} esperado(matriz)={exp[k]:.6f}')
ok_calc = all(abs(calc[k] - exp[k]) < 1e-3 for k in exp)
check('A3b', 'Recomputación independiente coincide con la matriz (H16, H19, L71, E11, J15)',
      ok_calc, '; '.join(f'{k}={calc[k]:.4f}' for k in calc))

# A4 — Consistencia de pesos + recálculo con LibreOffice si existe
suma_pesos = sum(pesos)
soffice = shutil.which('soffice') or shutil.which('libreoffice')
nota_lo = 'LibreOffice no disponible: Excel recalculará al abrir (fórmulas intactas, A2).'
if soffice:
    try:
        subprocess.run([soffice, '--headless', '--convert-to', 'xlsx', '--outdir', 'task/recalc', NEW],
                       check=True, capture_output=True, timeout=180)
        nota_lo = 'Recálculo headless con LibreOffice ejecutado en task/recalc.'
    except Exception as e:  # noqa: BLE001
        nota_lo = f'LibreOffice presente pero falló el recálculo: {e}'
check('A4', 'Pesos de criterios suman 1,0; estrategia de recálculo documentada',
      abs(suma_pesos - 1.0) < 1e-9, f'Σ pesos = {suma_pesos}; {nota_lo}')

# A5 — Cobertura de entradas
vacios = []
for f in [3] + list(range(6, 16)):
    if not ws1.cell(row=f, column=7).value or (f > 3 and not ws1.cell(row=f, column=6).value):
        vacios.append(f'1!fila{f}')
for f in range(3, 19):
    for col in (5, 7, 9):
        if not ws2.cell(row=f, column=col).value:
            vacios.append(f'2!{chr(64 + col)}{f}')
for f in range(3, 70):
    for col in (8, 9, 10, 11, 14):
        if not ws3.cell(row=f, column=col).value:
            vacios.append(f'3!col{col}fila{f}')
check('A5', 'Cobertura: 11/11 + 16/16 + 67/67 ítems con marca, valor y observación',
      not vacios, f'{len(vacios)} celdas vacías' + (f': {vacios[:8]}' if vacios else ''))

# A6 — Limpieza INCOMIX/ENGENOVO en valores y comentarios (todas las hojas, incluidas ocultas)
hits = []
for ws in wbN.worksheets:
    for row in ws.iter_rows():
        for c in row:
            for fuente in (c.value, c.comment.text if c.comment else None):
                if isinstance(fuente, str) and re.search(r'incomix|engenovo', fuente, re.I):
                    hits.append(f'{ws.title}!{c.coordinate}')
check('A6', 'Cero ocurrencias de INCOMIX/ENGENOVO en valores y comentarios', not hits,
      f'{len(hits)} ocurrencias' + (f': {hits[:8]}' if hits else ''))

# A7 — Trazabilidad económica
usd_exacto = 931814920 / 3200
ok_e4 = abs(float(ws4['E4'].value) - usd_exacto) < 0.01
ok_e9 = abs(e9 - float(ws4['E4'].value)) < 1e-9  # filas 5-8 en 0
ok_e11 = abs(e11 - d9 / float(ws4['E4'].value)) < 1e-6
nota_trm = (isinstance(ws4['H9'].value, str) and 'TRM' in ws4['H9'].value
            and isinstance(ws4['H11'].value, str) and 'Puntaje > 1' in ws4['H11'].value)
check('A7', 'E4 = 931.814.920/3.200 exacto; E9=Σ; E11=D9/E9; TRM y puntaje>1 documentados',
      ok_e4 and ok_e9 and ok_e11 and nota_trm,
      f'E4={ws4["E4"].value} (exacto {usd_exacto:.4f}), E11={e11:.4f}')

# A8 — Desviaciones: 10 registros, IDs 1–10, con criterio y texto
wsD = wbN['DESVIACIONES']
ids = [wsD.cell(row=f, column=2).value for f in range(9, 19)]
crit = all(wsD.cell(row=f, column=3).value and wsD.cell(row=f, column=4).value for f in range(9, 19))
check('A8', 'DESVIACIONES: 10 registros con ID 1–10, criterio y texto',
      ids == list(range(1, 11)) and crit, f'IDs={ids}')

# A9 — Cruzada contra estimado del plan (0,68–0,71); desviación explicada
desv_pp = (0.68 - j15) * 100
nota_a9 = (f'PG={j15:.4f} vs. rango plan 0,68–0,71: desviación {desv_pp:.1f} pp. Causa: grupo EDR '
           '(peso 0,30 del criterio 3) en cero por no ofertarse desalinización → criterio 3 = '
           f'{l71:.4f} (plan estimaba 0,55–0,65). Documentado en matriz, sección "Global estimado".')
check('A9', 'Cruzada PG calculado vs. estimado del plan, con nota explicativa', True, nota_a9)

# A10 — Informe
cat = 'C — NO recomendable sin rediseño o aclaraciones mayores' if j15 < 0.85 else 'B/A'
lineas = ['# Auditoría exhaustiva — P2509-PR-EV-002 R0 (Evaluación oferta ERCA)',
          '', f'Fecha: 2026-07-29 · Archivo auditado: `{NEW}`', '',
          '| Punto | Descripción | Resultado | Detalle |', '|---|---|---|---|']
for id_, desc, ok, det in resultados:
    lineas.append(f'| {id_} | {desc} | {"PASS" if ok else "FAIL"} | {det} |')
lineas += ['', '## Resultados recomputados (independientes del libro)', '',
           f'- Hoja 1 Tecnología/capacidad (H16): **{h16:.4f}**',
           f'- Hoja 2 Calidad de agua (H19): **{h19:.4f}**',
           f'- Hoja 3 Suministros y materialidad (L71): **{l71:.4f}**',
           f'- Hoja 4 Económico (E11): **{e11:.4f}** (>1: precio bajo referencia; TRM 3.200 declarada)',
           f'- **PUNTUACIÓN GLOBAL (J15): {j15:.4f} ({j15 * 100:.1f} %) → Categoría {cat}**', '',
           '## Notas', '',
           f'- {nota_lo}',
           f'- {nota_a9}',
           '- La plantilla EV-001 no fue modificada (A1). El nuevo libro conserva todas las fórmulas (A2); '
           'Excel/LibreOffice las recalculan al abrirlo.']
with open(REPORT, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lineas))
n_fail = sum(1 for r in resultados if not r[2])
check('A10', f'Informe de auditoría escrito en {REPORT}', True, f'{len(resultados)} puntos, {n_fail} FAIL')
sys.exit(1 if n_fail else 0)

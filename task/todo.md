# Plan: Evaluación de la oferta ERCA COT-697-26 (P2509-PR-EV-002 R0)

## Contexto

- Objetivo: generar un nuevo libro Excel de evaluación de la oferta ERCA contra el pliego
  P2509-PR-ESP-001 rev 1, usando el libro EV-001 como plantilla SIN modificarlo.
- Cliente / Proyecto DML: BRINSA — PTARIT Cajicá, Proyecto P2509.
- Normas aplicables: Res. 0631/2015, Res. 1256/2021, Decreto 1076/2015, CTI WTB-148
  (referencia de reuso en torres), RETIE, NSR-10, API 650, ANSI, ISA.
- Plan detallado aprobado: ver plan de sesión (ultraplan EV-002, 2026-07-29).

## Supuestos clave

- [x] TRM 3.200 COP/USD definida por el usuario (declarada como supuesto del evaluador;
      sensibilidad documentada: a 4.200 COP/USD → USD 221.860).
- [x] El contenido INCOMIX de la plantilla se reemplaza; el nuevo documento solo contiene ERCA.
- [x] Convención de marcas igual a EV-001: "no indica" = Parcial; "declara valor que supera el
      límite" = No cumple; cadenas de marca copiadas programáticamente de la plantilla (glifo
      mojibake en "No cumple").
- [x] La fórmula económica E11 = D9/E9 se conserva aunque el puntaje supere 1 (fidelidad a la
      plantilla; se documenta en observaciones).

## Tareas

- [x] T1. Registrar SHA-256 del original y crear este `task/todo.md`.
- [x] T2. Matriz de evaluación `task/matriz_evaluacion_erca.md` (11 + 16 + 67 ítems, marca +
      evidencia archivo:línea).
- [x] T3. Script `task/build_eval_erca.py` (lee plantilla, escribe entradas, guarda archivo
      nuevo `documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx`).
- [x] T4. Ejecutar el script y generar el nuevo Excel.
- [x] T5. Auditoría exhaustiva A1–A10 → `task/auditoria_P2509-PR-EV-002.md`
      (script `task/audit_eval_erca.py`). Resultado: 10/10 PASS.
- [x] T6. Actualizar `memoria/` (oferta ERCA, preguntas abiertas, enlace EV-001↔EV-002) y
      `contexto.md`.

## Riesgos / Puntos de verificación (todos verificados en auditoría)

- [x] Marcas con cadenas exactas de la plantilla (A3a: solo 3 cadenas en el libro).
- [x] Fórmulas de la plantilla intactas celda a celda en el nuevo libro (A2: 0 diferencias).
- [x] SHA-256 del original idéntico antes/después (A1).
- [x] 0 ocurrencias de "INCOMIX"/"ENGENOVO" en el nuevo libro (A6).
- [x] Recomputación independiente de H16, H19, L71, E11, J15 (A3b: coincide con la matriz).
- [x] Puntaje global calculado vs. estimado del plan (A9: desviación 6,0 pp, explicada).

## Revisión

- Resumen de cambios: se generó el libro nuevo de evaluación de la oferta ERCA
  (`documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx`) desde la
  plantilla EV-001 sin modificarla (SHA-256 verificado antes/después). Matriz de 11+16+67
  ítems con evidencia (`task/matriz_evaluacion_erca.md`); script reproducible
  (`task/build_eval_erca.py`); auditoría independiente 10/10 PASS
  (`task/audit_eval_erca.py` → `task/auditoria_P2509-PR-EV-002.md`).
- Resultados: tecnología 0,6750; calidad agua 0,4688; suministros 0,3541; económico 1,3222;
  **global 0,6197 (62,0 %) → categoría C: no recomendable sin rediseño o aclaraciones mayores**.
- Desviaciones respecto al plan: el global quedó 6,0 pp por debajo del rango estimado
  (0,68–0,71) porque el grupo EDR (peso 0,30 del criterio 3) quedó en cero al no ofertarse
  desalinización; el plan estimaba el criterio 3 en 0,55–0,65 y quedó en 0,3541. Justificado
  en la matriz y en la auditoría (A9).
- Limitaciones conocidas: marcas asignadas con la convención de EV-001 ("no indica" = Parcial);
  la TRM 3.200 COP/USD es supuesto del evaluador (pendiente de confirmar; editar E4 recalcula);
  openpyxl no recalcula valores cacheados (las fórmulas están intactas y Excel los recalcula al
  abrir; LibreOffice no disponible en el equipo para verificación headless); la Tabla 2 del
  pliego (calidad de efluente) sigue sin extraerse.
- Trabajo futuro recomendado: extraer Tabla 2 del pliego (imagen/OCR), confirmar TRM, verificar
  vigencia de la oferta ERCA (vence ~2026-08-07), completar hoja `6. PFD & P&ID`, y emitir las
  solicitudes de aclaración a ERCA con las 10 desviaciones registradas.
- Archivos entregables: el libro EV-002 (ruta anterior), `task/matriz_evaluacion_erca.md`,
  `task/auditoria_P2509-PR-EV-002.md`, `task/build_eval_erca.py`, `task/audit_eval_erca.py`.

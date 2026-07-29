---
tags: [P2509, bloqueos, pendientes]
---
# Preguntas abiertas y bloqueos

Del [[Proyecto P2509 PTARIT]]. Actualizar al resolver cada ítem.

## Bloqueos de datos (pliego)
- [ ] **Tabla 2 del pliego (calidad de efluente requerido) vacía en la extracción** —
  probablemente imagen en el PDF. Extraerla con OCR/lectura visual o pedirla a BRINSA. Sin ella
  no hay garantías de proceso numéricas exigibles. ([[Pliego P2509-PR-ESP-001]] §10)
- [ ] Verificar alineación de columnas de la Tabla 1 contra el PDF original antes de congelar
  [[Caracterización afluente]].
- [ ] Inconsistencia dimensional TD-001: 15 min a "1 m³/día" = 0,01 m³, no 1,5 m³ útiles →
  el caudal de la corriente de hipoclorito es probablemente 1 m³/h. Aclarar con BRINSA.
- [ ] Campos "XX / DEFINIR BRINSA": tiempo de ejecución (§24), garantías (§26), impuestos (§31),
  adjudicación (§32), visita obligatoria (§34), entrega de ofertas (§35).
- [ ] Diagrama P2509-PR-PL-001 Rev 3 citado pero no incluido en la carpeta — solicitarlo.

## Decisiones de evaluación (DML)
- [x] ~~Incorporar [[Oferta ERCA COT-697-26]] al libro de evaluación~~ → **hecho como documento
  nuevo** `documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx`
  (2026-07-29), generado desde la plantilla EV-001 sin modificarla (auditoría 10/10 PASS).
- [ ] Confirmar la TRM usada en EV-002: 3.200 COP/USD (supuesto del evaluador, por debajo del
  mercado reciente). Si cambia, recalcular E4 y E11 (fórmulas vivas: basta editar E4).
- [ ] Verificar vigencia de la oferta ERCA (30 días desde 2026-07-08 → **vence ~2026-08-07**).
- [ ] Completar hoja `6. PFD & P&ID` (vacía en ambos libros).
- [ ] Definir si la referencia de calidad para ambos oferentes es CTI WTB-148 (ya aplicada a
  INCOMIX y ERCA) y exigir garantía contractual de calidad de agua a ambos.

## Infraestructura / entregables
- [ ] **Push a GitHub pendiente**: repo local listo (rama `main`, commit inicial hecho,
  `.gitignore` excluye `.obsidian/`); remoto `origin = https://github.com/Carotero-blip/P2509-Ptarit.git`.
  Bloqueo: credencial de Windows con la cuenta INGENDESING (sin permiso sobre el repo de
  Carotero-blip) y el login interactivo de Git Credential Manager se canceló dos veces.
  Reintentar con login como Carotero-blip o con PAT (permiso `repo`) → `git push -u origin main`.

## Aclaraciones a elevar a oferentes
- [ ] ERCA: 7 inconsistencias listadas en [[Oferta ERCA COT-697-26]] (Tabla 3 inviable, sin
  remoción de TDS, voltajes 460/380 V-50 Hz, aireación, DAF, MBR "anaerobio", datos de sitio).
- [ ] INCOMIX: 10 desviaciones en [[Evaluación de ofertas P2509-PR-EV-001]] (balances de masa,
  materiales, tanques excluidos, garantías).

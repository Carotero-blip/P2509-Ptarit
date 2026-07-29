# Auditoría exhaustiva — P2509-PR-EV-002 R0 (Evaluación oferta ERCA)

Fecha: 2026-07-29 · Archivo auditado: `documentos/03_evaluacion/P2509-PR-EV-002-R0- Evaluacion Oferta ERCA PTARI.xlsx`

| Punto | Descripción | Resultado | Detalle |
|---|---|---|---|
| A1 | SHA-256 del original EV-001 sin cambios | PASS | 164f5305d9b085f6… |
| A2 | Hojas, estados, fórmulas y celdas combinadas idénticas a la plantilla | PASS | 0 diferencias |
| A3a | Solo 3 cadenas de marca distintas en todo el libro (sin "error" posible) | PASS | 3 cadenas: ['Ä No cumple', '☑ Cumple', '⚠️ Parcial'] |
| A3b | Recomputación independiente coincide con la matriz (H16, H19, L71, E11, J15) | PASS | H16=0.6750; H19=0.4688; L71=0.3541; E11=1.3222; J15=0.6197 |
| A4 | Pesos de criterios suman 1,0; estrategia de recálculo documentada | PASS | Σ pesos = 1.0; LibreOffice no disponible: Excel recalculará al abrir (fórmulas intactas, A2). |
| A5 | Cobertura: 11/11 + 16/16 + 67/67 ítems con marca, valor y observación | PASS | 0 celdas vacías |
| A6 | Cero ocurrencias de INCOMIX/ENGENOVO en valores y comentarios | PASS | 0 ocurrencias |
| A7 | E4 = 931.814.920/3.200 exacto; E9=Σ; E11=D9/E9; TRM y puntaje>1 documentados | PASS | E4=291192.16 (exacto 291192.1625), E11=1.3222 |
| A8 | DESVIACIONES: 10 registros con ID 1–10, criterio y texto | PASS | IDs=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10] |
| A9 | Cruzada PG calculado vs. estimado del plan, con nota explicativa | PASS | PG=0.6197 vs. rango plan 0,68–0,71: desviación 6.0 pp. Causa: grupo EDR (peso 0,30 del criterio 3) en cero por no ofertarse desalinización → criterio 3 = 0.3541 (plan estimaba 0,55–0,65). Documentado en matriz, sección "Global estimado". |

## Resultados recomputados (independientes del libro)

- Hoja 1 Tecnología/capacidad (H16): **0.6750**
- Hoja 2 Calidad de agua (H19): **0.4688**
- Hoja 3 Suministros y materialidad (L71): **0.3541**
- Hoja 4 Económico (E11): **1.3222** (>1: precio bajo referencia; TRM 3.200 declarada)
- **PUNTUACIÓN GLOBAL (J15): 0.6197 (62.0 %) → Categoría C — NO recomendable sin rediseño o aclaraciones mayores**

## Notas

- LibreOffice no disponible: Excel recalculará al abrir (fórmulas intactas, A2).
- PG=0.6197 vs. rango plan 0,68–0,71: desviación 6.0 pp. Causa: grupo EDR (peso 0,30 del criterio 3) en cero por no ofertarse desalinización → criterio 3 = 0.3541 (plan estimaba 0,55–0,65). Documentado en matriz, sección "Global estimado".
- La plantilla EV-001 no fue modificada (A1). El nuevo libro conserva todas las fórmulas (A2); Excel/LibreOffice las recalculan al abrirlo.
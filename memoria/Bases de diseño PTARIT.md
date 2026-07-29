---
tags: [P2509, bases-de-diseno, congelado]
---
# Bases de diseño PTARIT (congeladas)

Fuente: [[Pliego P2509-PR-ESP-001]] (rev 1). NO revisar sin aprobación de BRINSA/DML.
Parte de [[Proyecto P2509 PTARIT]].

## Caudal y márgenes
- Flujo de diseño: **25 m³/día** (ESP §8). Sin caudal pico/horario especificado.
- Márgenes de garantía: **+10 % caudal** y **+20 % carga orgánica** del afluente (ESP §8, §10).
- Homogenización: tanques ≈25 m³ (1 día de retención).

## Fuentes del afluente (ESP §9)
1. Enjuagues y lavados CIP de la planta PCH (detergentes, lavalozas, quitamanchas,
   blanqueador gel, limpiadores, batch, especialidades, premezclas).
2. Tanque subterráneo.
3. Tanque negro — incluye corriente del foso de la planta de hipoclorito (cloro libre hasta
   ~100 mg/L → requiere decloración previa al TK-001 de recibo).
- El proponente debió caracterizar a su costo antes de ofertar. Valores: [[Caracterización afluente]].

## Destino del efluente
- Reuso interno como make-up de torre de enfriamiento TG4 → tanque TK-500 (ESP §2).
- Cumplimiento: Decreto 1076/2015, **Res. 0631/2015** (sector PCH), **Res. 1256/2021** (reuso)
  + licencia ambiental. Plan de Gestión de Riesgo de Vertimientos obligatorio (ESP §6).
- Referencia de calidad adoptada por DML en la evaluación: **CTI Guideline WTB-148**
  (make-up de torres). Ver [[Evaluación de ofertas P2509-PR-EV-001]].

## Condiciones del sitio (ESP §4)
- Altitud 2 558 msnm; T promedio 16 °C; HR 67 %; viento máx 14 km/h.
- Amenaza sísmica intermedia (NSR-10).
- Energía a cero metros en tablero del proveedor: **480 VAC / 60 Hz**; control 24 VDC (ESP §13.j).

## Tren de tratamiento prescrito (ESP §12.1, etapas "informativas")
1. Pretratamiento: trampa de grasas, bombeo, cribado, homogeneización, **decloración**
   (corriente fuente 2), aireación, dosificación química.
2. Fisicoquímico: **DAF** + dosificación + medición en línea pH/turbiedad entrada-salida +
   filtro rotativo o criba estática.
3. Biológico: **MBR aerobio** + nutrientes + aireación + tanque de desinfección.
4. Lodos: digestor + deshidratación + tanque de agua recuperada; autonomía ≥10 h (ESP §12.5).

## Decloración prescrita en detalle (ESP §7)
- Tanque TD-001 ≥1,5 m³ útil (HDPE/FRP), TRH 15 min ⚠️ (inconsistencia dimensional, ver
  [[Preguntas abiertas]]); agitador 0,37 kW SS316L velocidad variable.
- Bisulfito de sodio, bomba de membrana 0,1–5 L/h, lazo cerrado ORP.
- Instrumentación: ORP −200 a +500 mV, pH 0–14, 4–20 mA HART, PLC + HMI, tubería PVC/CPVC.
- Desempeño exigido: cloro libre **100 mg/L → <0,1 mg/L (ORP < +50 mV)**; prueba de 8 h continuas.

## Redundancias y automatización (ESP §13)
- Todas las operaciones automáticas; **todas las etapas de bombeo con stand-by**.
- Flujómetros entrada/salida PTARIT; niveles de tanques; válvulas automáticas;
  medición/dosificación/control de cloro en efluente de salida.

## Eléctrico, control y marcas homologadas
- Motores: TEFC IE4, clase F, FS 1,15, 480 V 60 Hz; marcas US Motor/Siemens/WEG; azul RAL 5009.
- Tableros plásticos a intemperie + certificado **RETIE**; CCM 480 V.
- PLC del paquete con 1 AI de reserva (señal flujómetro a TK-500) + puerto **Modbus TCP/IP**.
- Dosificadoras **Milton Roy**; centrífugas ANSI **Goulds/Sulzer/Flowserve**, acople Falk.
- Tubería PVC Sch 40/80; acero al carbón con epóxica; inoxidable entregado pasivado.

## Normas citadas (ESP)
API 650, ANSI (bombas/tubería), AISC (1986), AWS D1.1, ASTM, ISA (P&ID), IEC/NEC, NEMA, IEEE,
NFPA, SAMA, **RETIE**, NSR-10; pintura SSPC + ASTM D4541.

## Alcance: exclusiones
- **Obra civil por cuenta de BRINSA** (el proveedor entrega la ingeniería civil de su tecnología).
  Se recomienda contenerización (ESP §7).
- Detalle de suministros del cliente: hoja `5. SUMINISTROS BRINSA` del libro de evaluación.

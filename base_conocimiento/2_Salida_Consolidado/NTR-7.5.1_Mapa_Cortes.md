---


id: NTR-7.5.1
titulo: "Mapa Completo de Cortes por Especie y Rendimiento"
subtitulo: "Conoce tu animal. Cada corte tiene un nombre, un peso y un destino."
tipo: Nota de Referencia Rápida
estado: Validado
version: 4.2-Piedra_Rosetta
fecha_creacion: 2026-06-06
fecha_modificacion: 2026-06-06
autor: Proyecto Cassandra
capa: 7
capitulo: 7
jerarquia: Derivada
padre: PC-7.5 Principios de Sacrificio Humanitario y Faenado Sanitario
tags: [cortes, despiece, rendimiento, mapa cárnico, bovino, porcino, ovino, caprino, ave]
categorias: [Referencia Rápida, Despiece]
alias: [Mapa de Cortes, Guía de Despiece, Tabla de Rendimiento]
tema_principal: "Referencia visual y numérica completa de todos los cortes por especie animal"
temas_secundarios: [rendimiento por corte, peso estimado, método de conservación ideal, uso culinario]
nivel: Referencia
criticidad: 🟡 Alta
complejidad: Media
dificultad: Baja
tiempo_lectura: 15
aplicacion: "Despiece rápido, planificación de conservación, cálculo de raciones"
ecuador:
  costa: true
  sierra: true
  amazonia: true
  galapagos: true
conexiones:
  padre: [PC-7.5 Principios de Sacrificio Humanitario y Faenado Sanitario]
  hermanas: [NTR-7.5.4 Tabla de Vida Útil y Conservación]
  relacionados: [NTA-7.5-A Anatomía y Cortes, NTA-7.5-E Maduración de la Carne]
auditoria:
  completitud: 100%
  coherencia: Validado
  redundancia: Baja
  calidad: Alta
---

# 🗺️ NTR-7.5.1: MAPA COMPLETO DE CORTES POR ESPECIE Y RENDIMIENTO

> [!abstract] 📋 RESUMEN DE RENDIMIENTO POR ESPECIE
> | Especie | Peso vivo | Peso en canal | % Rendimiento | Carne aprovechable | Grasa útil | Huesos |
>|---------|:---------:|:-------------:|:-------------:|:------------------:|:----------:|:------:|
> | **Vaca** | 250-400kg | 130-220kg | 52-55% | 80-130kg | 15-30kg | 25-40kg |
> | **Novillo** | 350-500kg | 190-280kg | 54-56% | 110-160kg | 20-40kg | 35-55kg |
> | **Cerdo** | 80-120kg | 55-85kg | 70-72% | 35-55kg | 12-20kg | 6-8kg |
> | **Cabra** | 30-50kg | 15-25kg | 48-52% | 8-14kg | 2-4kg | 3-5kg |
> | **Oveja** | 40-60kg | 20-32kg | 50-53% | 12-18kg | 3-5kg | 4-6kg |
> | **Pollo** | 2-3kg | 1.4-2.1kg | 70-72% | 1.0-1.5kg | 0.1-0.2kg | 0.2-0.3kg |
> | **Pavo** | 5-8kg | 3.5-5.6kg | 70-72% | 2.5-4.0kg | 0.3-0.5kg | 0.5-0.8kg |
> | **Conejo** | 3-5kg | 1.8-3.0kg | 60-62% | 1.2-2.0kg | 0.1-0.2kg | 0.3-0.5kg |
> | **Cuy** | 1-1.5kg | 0.6-0.9kg | 60-62% | 0.4-0.6kg | 0.05-0.1kg | 0.1-0.15kg |

---

## 1.0 CORTES BOVINOS — MAPA COMPLETO

> [!example] 📐 DIAGRAMA COMPLETO DE CORTES BOVINOS
> ```
>     MEDIA CANAL BOVINA — VISTA LATERAL
>     
>     ╔═══════════════════════════════════════════════════════════╗
>     ║  CUELLO (5-8kg)                                           ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Uso: sopas, guisos, caldo, carne molida             │   ║
>     ║  │ Conservación: deshidratado 1-2 sem, salado 2-3 sem  │   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╠═══════════════════════════════════════════════════════════╣
>     ║  PALETA / ESPALDILLA (15-20kg)                             ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Sub-cortes: asado de pala, carne para moler,        │   ║
>     ║  │   ossobuco de paleta, sobrebarriga de paleta         │   ║
>     ║  │ Uso: guisos largos, carne molida, asado lento       │   ║
>     ║  │ Conservación: salado+secado 3-4 sem, ahumado 4-6sem │   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╠═══════════════════════════════════════════════════════════╣
>     ║  PECHO / BRISKET (8-12kg)                                  ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Sub-cortes: pecho plano, pecho punta                  │   ║
>     ║  │ Uso: ahumado lento, cecina, guiso, carne mechada     │   ║
>     ║  │ Conservación: cecina 3-4 sem, ahumado 4-6 sem       │   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╠═══════════════════════════════════════════════════════════╣
>     ║  COSTILLAR / RIBS (10-15kg)                                ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Sub-cortes: costilla corta, costilla premium (7-12),  │   ║
>     ║  │   entrecot, lomo alto                                 │   ║
>     ║  │ Uso: asado directo, parrilla, brasa                  │   ║
>     ║  │ Conservación: salado 2-3 sem, ahumado 3-4 sem       │   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╠═══════════════════════════════════════════════════════════╣
>     ║  LOMO / BACKSTRAP (8-12kg) ← CORTE PREMIUM                 ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Sub-cortes: lomo fino, solomillo, churrasco,          │   ║
>     ║  │   bife de chorizo, bife angosto                       │   ║
>     ║  │ Uso: asado directo, filete, parrilla premium         │   ║
>     ║  │ Conservación: salado+secado 2-3 sem, ahumado 3-4 sem│   ║
>     ║  │ PRIORIDAD: consumir o conservar primero              │   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╠═══════════════════════════════════════════════════════════╣
>     ║  FALDA / VENTRESCA / MATAMBRE (6-10kg)                     ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Sub-cortes: falda, matambre, vacío, colita de cuadril │   ║
>     ║  │ Uso: cecina, carne mechada, guiso, parrilla (vacío)  │   ║
>     ║  │ Conservación: cecina 3-4 sem, salado 2-3 sem        │   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╠═══════════════════════════════════════════════════════════╣
>     ║  CADERA / REDONDO / NALGA (15-25kg)                        ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Sub-cortes: cuadril, nalga, pulpa negra, pulpa blanca, │   ║
>     ║  │   picanha, tapa de cuadril, bola de lomo              │   ║
>     ║  │ Uso: asado, cecina, carne molida, parrilla (picanha)  │   ║
>     ║  │ Conservación: cecina 2-3 sem, salado 3-4 sem        │   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╠═══════════════════════════════════════════════════════════╣
>     ║  PIERNA / OSOBUCO / TORTUGA (8-15kg)                       ║
>     ║  ┌─────────────────────────────────────────────────────┐   ║
>     ║  │ Sub-cortes: osobuco, tortuga, lagarto, tapapecho      │   ║
>     ║  │ Uso: guisos largos, caldos, sopas de hueso           │   ║
>     ║  │ Conservación: caldo concentrado 2-3 sem, seco 1-2sem│   ║
>     ║  └─────────────────────────────────────────────────────┘   ║
>     ╚═══════════════════════════════════════════════════════════╝
>     
>     PESO TOTAL EN CANAL: ~70-117kg (de 200-250kg vivo)
>     RENDIMIENTO EN CARNE: 55-60% del peso en canal
> ```

### 1.1 Detalle de Cortes Secundarios Bovinos

> [!info] 📋 CORTES SECUNDARIOS — USO Y CONSERVACIÓN
> | Corte secundario | Ubicación | Peso | Textura | Mejor uso | Mejor conservación |
>|-----------------|-----------|:----:|---------|-----------|-------------------|
> | **Solomillo** | Interior del lomo | 2-3kg | Muy tierna | Filete, tartar | Ahumado 3-4 sem |
> | **Bife de chorizo** | Lomo alto | 3-4kg | Tierna | Parrilla, asado | Cecina 2-3 sem |
> | **Picanha** | Tapa de cuadril | 1-2kg | Tierna-grasosa | Parrilla | Salado 2-3 sem |
> | **Vacío** | Falda inferior | 3-5kg | Media, fibrosa | Parrilla lenta, guiso | Cecina 3-4 sem |
> | **Colita de cuadril** | Base de la cadera | 1-2kg | Tierna | Asado rápido | Salado 2-3 sem |
> | **Sobrebarriga** | Abdomen, bajo costillas | 2-4kg | Grasosa, fibrosa | Guiso largo, mechada | Cecina 3-4 sem |
> | **Matambre** | Entre cuero y costillas | 1-2kg | Delgada, fibrosa | Arrollado, parrilla | Cecina 2-3 sem |
> | **Ossobuco** | Pierna con hueso | 2-3kg | Dura, gelatinosa | Guiso largo, caldo | Caldo concentrado |
> | **Lagarto** | Lateral del lomo | 1-2kg | Media | Asado, parrilla | Salado 2-3 sem |
> | **Pulpa negra** | Cadera interna | 3-5kg | Firme | Guiso, milanesa | Cecina 2-3 sem |
> | **Pulpa blanca** | Cadera externa | 3-5kg | Media | Asado, guiso | Salado 3-4 sem |
> | **Aguja** | Cuello bajo | 2-3kg | Dura | Sopa, guiso largo | Deshidratado 1-2 sem |

---

## 2.0 CORTES PORCINOS — MAPA COMPLETO

> [!example] 📐 DIAGRAMA DE CORTES PORCINOS
> ```
>     MEDIA CANAL PORCINA — VISTA LATERAL
>     
>     ╔═══════════════════════════════════════════════╗
>     ║  CABEZA (5-8kg)                                ║
>     ║  Uso: queso de cerdo, gelatina, patitas        ║
>     ╠═══════════════════════════════════════════════╣
>     ║  PALETA (5-8kg)                                ║
>     ║  Sub: paleta entera, aguja de cerdo            ║
>     ║  Uso: chorizos, guisos, pulled pork            ║
>     ╠═══════════════════════════════════════════════╣
>     ║  LOMO (6-10kg)                                 ║
>     ║  Sub: lomo fino, chuleta de lomo, solomillo    ║
>     ║  Uso: chuleta asada, cecina, asado             ║
>     ╠═══════════════════════════════════════════════╣
>     ║  COSTILLAR (4-6kg)                             ║
>     ║  Sub: costillas baby back, spare ribs          ║
>     ║  Uso: asado directo, chorizo, ahumado          ║
>     ╠═══════════════════════════════════════════════╣
>     ║  PANCETA / TOCINO (8-12kg)                     ║
>     ║  Sub: tocino veteado, tocino dorsal, grasa pura║
>     ║  Uso: tocino ahumado, manteca, chicharrón      ║
>     ╠═══════════════════════════════════════════════╣
>     ║  JAMÓN (8-15kg)                                ║
>     ║  Sub: jamón entero, punta de jamón             ║
>     ║  Uso: jamón curado, asado, cecina              ║
>     ╠═══════════════════════════════════════════════╣
>     ║  PATAS (2-3kg)                                 ║
>     ║  Uso: gelatina, patitas en salsa, consomé      ║
>     ╚═══════════════════════════════════════════════╝
>     
>     PESO TOTAL EN CANAL: ~38-62kg (de 80-120kg vivo)
>     RENDIMIENTO EN CARNE: 65-70% del peso en canal
> ```

---

## 3.0 CORTES DE OVEJA Y CABRA

> [!info] 📋 CORTES CAPRINOS Y OVINOS
> | Corte | Cabra (30-50kg vivo) | Oveja (40-60kg vivo) | Uso ideal |
>|-------|:--------------------:|:--------------------:|-----------|
> | **Pierna** | 3-5kg | 4-7kg | Asado al horno, guiso |
> | **Lomo / Costillar** | 2-3kg | 3-5kg | Chuletas, asado |
> | **Paleta** | 2-4kg | 3-5kg | Guiso largo, estofado |
> | **Pecho** | 1-2kg | 2-3kg | Relleno, guiso |
> | **Cuello** | 1-1.5kg | 1.5-2kg | Sopa, guiso |
> | **Falda** | 1-2kg | 1.5-2.5kg | Mechada, guiso |
> | **Menudencias** | 1-2kg | 1.5-2.5kg | Caldo, guiso |

> [!tip] 💡 DIFERENCIA CLAVE CABRA vs. OVEJA
> - **Cabra:** Carne más magra, sabor más fuerte, grasa más dura. Ideal para guisos largos y cecina.
> - **Oveja:** Carne más grasosa, sabor más suave, grasa más blanda. Ideal para asados y embutidos.

---

## 4.0 CORTES DE AVES

> [!info] 📋 CORTES DE POLLO Y PAVO
> | Corte | Pollo (2-3kg vivo) | Pavo (5-8kg vivo) | Uso ideal |
>|-------|:------------------:|:-----------------:|-----------|
> | **Pechuga** | 0.4-0.6kg | 1.0-1.5kg | Asado, milanesa, seco |
> | **Muslo** | 0.2-0.3kg | 0.5-0.7kg | Asado, guiso, fritura |
> | **Contramuslo** | 0.15-0.25kg | 0.4-0.6kg | Asado, guiso |
> | **Alas** | 0.15-0.2kg | 0.3-0.5kg | Fritura, asado |
> | **Menudencias** | 0.1-0.15kg | 0.2-0.3kg | Caldo, guiso |
> | **Carcasa** | 0.5-0.7kg | 1.2-1.8kg | Caldo, sopa |
> | **Patas** | 0.05-0.1kg | 0.15-0.25kg | Caldo, gelatina |

---

## 5.0 CORTES DE CONEJO Y CUY

> [!info] 📋 CORTES DE CONEJO (3-5kg vivo) Y CUY (1-1.5kg vivo)
> | Corte | Conejo | Cuy | Uso ideal |
>|-------|:------:|:---:|-----------|
> | **Piernas traseras** | 0.4-0.6kg | 0.15-0.2kg | Asado, guiso |
> | **Lomo** | 0.3-0.4kg | 0.1-0.15kg | Asado rápido |
> | **Piernas delanteras** | 0.2-0.3kg | 0.08-0.12kg | Guiso |
> | **Costillas** | 0.15-0.2kg | 0.05-0.08kg | Asado, fritura |
> | **Cabeza** | 0.1-0.15kg | 0.05-0.08kg | Caldo (tradicional) |
> | **Menudencias** | 0.1-0.15kg | 0.03-0.05kg | Caldo, guiso |

> [!tip] 💡 EL CUY EN ECUADOR
> El cuy es un alimento tradicional andino. Se faena entero (sin despiece) y se asa o fríe completo. **No se despieza.** El rendimiento en carne es ~60% del peso vivo.

---

## 6.0 PORCENTAJES DE RENDIMIENTO — RESUMEN VISUAL

> [!info] 📊 RENDIMIENTO COMPARADO
> ```
>     ANIMAL        →  CARNE    +  GRASA   +  HUESO   +  PÉRDIDA
>     ──────────────────────────────────────────────────────────
>     Vaca 250kg    →  52%      →   8%     →   12%    →   28%
>     Cerdo 100kg   →  55%      →  15%     →    5%    →   25%
>     Cabra 40kg    →  45%      →   5%     →    8%    →   42%
>     Oveja 50kg    →  48%      →   6%     →    8%    →   38%
>     Pollo 2.5kg   →  50%      →   5%     →   10%    →   35%
>     Conejo 4kg    →  45%      →   3%     →    8%    →   44%
>     Cuy 1.2kg     →  45%      →   5%     →    6%    →   44%
>     
>     NOTA: "Pérdida" incluye sangre, piel, contenido digestivo,
>     pelo/plumas, y evaporación durante oreo.
> ```

---

> [!quote] 📜
> *"Conoce cada corte. Cada uno tiene su lugar, su método y su momento. El lomo se asa. La falda se mecha. El hueso se hierve. Nada se bota."*
> — Arquitecto Principal, Proyecto Cassandra

---

> [!info] 📊 ESTADO DEL DOCUMENTO
> | Campo | Valor |
>|-------|-------|
> | **ID** | NTR-7.5.1 |
> | **Título** | Mapa Completo de Cortes por Especie y Rendimiento |
> | **Tipo** | Nota de Referencia Rápida |
> | **Especies cubiertas** | 7 (vaca, cerdo, cabra, oveja, pollo, pavo, conejo, cuy) |
> | **Cortes detallados** | 40+ |
> | **Apto para impresión de campo** | ✅ Confirmado |

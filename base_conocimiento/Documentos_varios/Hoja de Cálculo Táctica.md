### **Guía de Construcción: Hoja de Cálculo Táctica de Resiliencia**

**Software:** Microsoft Excel, LibreOffice Calc o Google Sheets.  
**Archivo:** Crea un nuevo archivo llamado SGOI_Maestro.xlsx.

---

### **Pestaña 1: DASHBOARD**

Esta es tu vista principal. Por ahora, la dejaremos en blanco. Aquí es donde irán los gráficos y los resúmenes de KPIs al final.

---

### **Pestaña 2: CONFIG**

Esta es la pestaña "cerebro". Contiene los datos de referencia.

**Tabla 1: Tabla Nutricional** (basada en NTA-0.3.1) 

| A | B |  
| :--- | :-: |  
| **Producto** | **Kcal por Unidad** |  
| Mermelada de Fresa (Frasco 500ml) | 1500 |  
| Papas (kg) | 770 |  
| Carne Seca (kg) | 3000 |  
| ... (etc.) | ... |

**Tabla 2: Censo Comunitario** (basada en PC-18.2)  

| A | B |
|---|---|
| C | **Miembro** |
| **Gremio** | **FTE** |
| Miguel | Técnico |
| 1.0 | Laura |
| Procesado | 1.0 |
| Elena | Producción |
| 0.75 | Carlos |
| Seguridad | 0.75 |
**Celda D1 (Demanda Calórica Diaria Total):** Introduce el número total de calorías que tu grupo necesita al día. Ej: 8000

---

### **Pestaña 3: REG_INVENTARIO**

Réplica del Libro Mayor del Almacén (NTR-19.3.2).

|   |   |   |   |   |
|---|---|---|---|---|
|A|B|C|D|E|
|**Fecha**|**Producto**|**Transacción**|**Entrada**|**Salida**|
|15/09/26|Papas (kg)|Cosecha B-4|58||
|05/10/26|Papas (kg)|Ración Semanal||15|
|15/07/26|Mermelada (Frasco)|Prod. Lote MER-01|24||

**Añadimos una columna F para el Balance:**  
En la celda F2, introduce esta fórmula y arrástrala hacia abajo:  
=SUMAR.SI(B:B; B2; D:D) - SUMAR.SI(B:B; B2; E:E)  
Traducción: "Para el producto de esta fila (B2), suma todas sus entradas en la columna D y réstale todas sus salidas en la columna E."

---

### **Pestaña 4: REG_HORAS_HOMBRE**

Réplica de la Hoja de Horas-Hombre (NTR-19.6.1).

|   |   |   |   |
|---|---|---|---|
|A|B|C|D|
|**Fecha**|**Miembro**|**Gremio**|**Horas**|
|01/10/26|Elena|Producción|6|
|01/10/26|Miguel|Técnico|8|
|02/10/26|Laura|Procesado|5|

---

### **Construcción del DASHBOARD (Pestaña 1)**

Ahora, volvemos a la primera pestaña y la llenamos con las fórmulas que leen los datos.

**Celda A1: Título "DÍAS DE AUTONOMÍA"**  
**Celda B1 (El KPI más importante):**

codeExcel

```
=SUMAPRODUCTO(SUMAR.SI(REG_INVENTARIO!B:B; CONFIG!A2:A100; REG_INVENTARIO!F:F); BUSCARV(CONFIG!A2:A100; CONFIG!A:B; 2; FALSO)) / CONFIG!D1
```

- **Desglose:**
    
    1. SUMAR.SI(...): Calcula el balance total de cada producto en el inventario.
        
    2. BUSCARV(...): Busca las calorías de cada producto en la pestaña CONFIG.
        
    3. SUMAPRODUCTO(...): Multiplica la cantidad de cada producto por sus calorías y suma todo.
        
    4. / CONFIG!D1: Divide las calorías totales entre la demanda diaria del grupo.
        
- **Resultado:** Te dará el número de días que podéis sobrevivir con vuestras reservas actuales.
    

**Celda A3: Título "HORAS TRABAJADAS (ÚLTIMOS 7 DÍAS)"**  
**Celda B3:**

codeExcel

```
=SUMAR.SI(REG_HORAS_HOMBRE!A:A; ">" & HOY()-7; REG_HORAS_HOMBRE!D:D)
```

- **Traducción:** "Suma todas las horas en la pestaña REG_HORAS_HOMBRE donde la fecha sea posterior a hace 7 días."
    

**Creación de un Gráfico (Ejemplo: Distribución de Trabajo por Gremio):**

1. **Crea una Tabla Dinámica:**
    
    - Ve a la pestaña REG_HORAS_HOMBRE.
        
    - Selecciona Insertar > Tabla Dinámica.
        
    - Arrastra el campo **"Gremio"** al área de **"Filas"**.
        
    - Arrastra el campo **"Horas"** al área de **"Valores"** (asegúrate de que esté configurado como "Suma").
        
2. **Crea el Gráfico:**
    
    - Selecciona los datos de tu nueva tabla dinámica.
        
    - Ve a Insertar > Gráfico > Gráfico Circular.
        
3. **Mueve el Gráfico:** Corta el gráfico y pégalo en tu pestaña DASHBOARD.

### **Plan de Acción: Implementación Completa del Nivel 2**

Voy a volver atrás, `NTR` por `NTR`, y te proporcionaré la **Guía de Implementación para la Hoja de Cálculo Táctica** para cada una. Esta guía incluirá:
1.  La estructura de la pestaña.
2.  Las fórmulas clave.
3.  Cómo se conecta con el `DASHBOARD`.

Empecemos desde la primera plantilla que creamos y pongámonos al día.

---
### **Guía de Implementación de Hoja de Cálculo para `NTR-19.2.1`**

**Pestaña:** `REG_SUELO_AGUA`

**Tabla 1: Registro de Enmiendas (Columnas A-F)**

| A | B | C | D | E | F |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Fecha** | **Bancal ID** | **Tipo de Enmienda** | **Cantidad** | **Unidad** | **Origen/Lote ID**|

-   **Entrada de Datos:** Manual.
-   **Fórmulas:** No se requieren fórmulas complejas aquí, es un registro directo.
-   **Conexión al Dashboard:** Los datos de esta tabla se pueden usar en tablas dinámicas para responder preguntas como: "¿Cuántas veces hemos añadido compost al Bancal B-3 este año?".

**Tabla 2: Registro Hídrico (Columnas H-L)**

| H | I | J | K | L |
| :--- | :--- | :--- | :--- | :--- |
| **Fecha** | **Precipitación (mm)** | **Riego (Litros)** | **Área Regada** | **Fuente** |

-   **Entrada de Datos:** Manual.
-   **Fórmulas y KPIs para el Dashboard:**
    -   **KPI: "Total Precipitación (Últimos 30 días)"**
        -   **Fórmula:** `=SUMAR.SI(H:H; ">" & HOY()-30; I:I)`
    -   **KPI: "Total Riego (Últimos 30 días)"**
        -   **Fórmula:** `=SUMAR.SI(H:H; ">" & HOY()-30; J:J)`
    -   **Gráfico:** Un gráfico de barras apiladas en el `DASHBOARD` que muestre, semana a semana, la proporción de agua proveniente de la lluvia vs. el riego.

---
### **Guía de Implementación de Hoja de Cálculo para `NTR-19.2.2`**

**Pestaña:** `REG_CULTIVOS`

**Tabla: Ficha de Bancal y Rendimiento**

| A | B | C | D | E | F | G |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Bancal ID** | **Superficie (m²)** | **Año** | **Cultivo** | **Fecha Siembra**| **Fecha Cosecha** | **Rendimiento (kg)** |
| B-1 | 12 | 2026 | Tomate 'Marmande'| 15/05/26 | 30/09/26 | 35 |
| B-2 | 12 | 2026 | Zanahoria 'Nantesa'| 15/03/26 | 15/07/26 | 18 |

-   **Entrada de Datos:** Manual.
-   **Fórmulas y KPIs para el Dashboard:**
    -   **Añadimos una Columna H: "Rendimiento (kg/m²)"**
        -   **Fórmula en H2:** `=SI(B2>0; G2/B2; 0)` y arrastrar hacia abajo.
    -   **KPI: "Mejor Cultivo por Rendimiento"**
        -   **Fórmula:** Se puede obtener con una combinación de `INDICE` y `COINCIDIR` buscando el valor `MAX` en la columna H.
    -   **Gráfico:** Un gráfico de barras en el `DASHBOARD` que compare el rendimiento (kg/m²) de cada bancal, permitiendo identificar visualmente las áreas más y menos productivas del huerto.

---
Y así sucesivamente. Me comprometo a proporcionarte este nivel de detalle técnico para **cada una de las plantillas `NTR`** que ya hemos definido y para las futuras.

### **Guía de Implementación del Sistema de Gestión (Nivel 2: Hoja de Cálculo)**

#### **1. Pestaña: REG_SUELO_AGUA**

- **Basada en:** [[NTR-19.2.1: Registro del Suelo y Agua]]
    
- **Datos a Registrar:** Fecha, Bancal ID, Enmienda, Cantidad, Lluvia (mm), Riego (L).
    
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **KPI (Número):** "Total Precipitación (Últimos 30 días)".
        
    - **KPI (Número):** "Total Riego (Últimos 30 días)".
        
    - **Gráfico (Línea):** Gráfico que muestra la evolución de la precipitación vs. el riego a lo largo del tiempo, para detectar tendencias de sequía.
        

#### **2. Pestaña: REG_CULTIVOS**

- **Basada en:** [[NTR-19.2.2: Planificación y Registro de Cultivos]]
    
- **Datos a Registrar:** Bancal ID, Superficie (m²), Cultivo, Variedad, Fecha Siembra, Fecha Cosecha, Rendimiento Total (kg).
    
- **Columnas con Fórmulas:**
    
    - **Rendimiento (kg/m²):** = [Rendimiento Total (kg)] / [Superficie (m²)]
        
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **Gráfico (Barras):** "Rendimiento por Bancal ( kg/m ²)", para comparar la productividad de diferentes áreas.
        
    - **KPI (Texto):** "Cultivo Más Productivo del Año" (basado en el máximo de la columna kg/m²).
        

#### **3. Pestaña: REG_SEMILLAS**

- **Basada en:** [[NTR-19.2.3: Inventario y Control de Semillas]]
    
- **Datos a Registrar:** Lote ID, Cultivo, Variedad, Origen/Año, Cantidad Inicial, Salidas, Balance, Tasa de Germinación (%).
    
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **KPI (Alerta):** Una celda que cambie de color o muestre "ALERTA" si el Balance de una semilla crítica (ej. Maíz) baja de un umbral definido.
        
        - **Fórmula:** =SI(BUSCARV("Maíz"; A:H; 8; FALSO) < 0.5; "ALERTA: STOCK BAJO DE MAÍZ"; "OK")
            

#### **4. Pestaña: REG_CONSERVAS_PROD**

- **Basada en:** [[NTR-19.3.1: Registro de Lote de Producción de Conservas]]
    
- **Datos a Registrar:** Fecha, Lote ID, Producto, Cantidad Producida (N° frascos, kg), Operador.
    
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **KPI (Número):** "Total Lotes Producidos (Últimos 30 días)".
        
    - **Gráfico (Circular):** "Distribución de la Producción por Tipo de Conserva" (ej. 40% Encurtidos, 30% Secos, 20% Mermeladas, 10% Curados).
        

#### **5. Pestaña: REG_ALMACEN**

- **Basada en:** [[NTR-19.3.2: Libro Mayor del Almacén de Alimentos]]
    
- **Datos a Registrar:** Fecha, Lote ID, Producto, Entrada, Salida.
    
- **Columnas con Fórmulas:**
    
    - **Balance:** Columna que calcula el stock actual de cada lote.
        
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **KPI (Número CRÍTICO):** **"Días de Autonomía Alimentaria"**. Este es el KPI más importante. Su fórmula será compleja, cruzando el balance de cada producto con su valor calórico (de una pestaña CONFIG) y dividiendo por la demanda diaria del grupo.
        
    - **Gráfico (Línea):** "Evolución de las Calorías Totales Almacenadas" a lo largo del tiempo.
        

#### **6. Pestaña: REG_MADURACION**

- **Basada en:** [[NTR-19.3.3: Registro de Maduración de Curados y Quesos]]
    
- **Datos a Registrar:** ID Pieza, Producto, Peso Verde, Peso Objetivo, Registro Semanal de Peso.
    
- **Columnas con Fórmulas:**
    
    - **% Pérdida de Peso Actual:** = ( [Peso Verde] - [Peso Actual] ) / [Peso Verde]
        
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **KPI (Tabla Resumen):** Una pequeña tabla que muestre las 3-5 piezas en proceso más importantes y su % de progreso hacia el peso objetivo.
        

#### **7. Pestaña: REG_INSUMOS**

- **Basada en:** [[NTR-19.3.4: Inventario de Insumos Críticos de Conservación]]
    
- **Datos a Registrar:** Insumo, Cantidad Inicial, Salidas, Balance, Nivel Mínimo de Stock.
    
- **KPIs/Gráricos para el DASHBOARD:**
    
    - **KPI (Alerta):** Una lista que muestre automáticamente cualquier insumo cuyo Balance sea inferior a su Nivel Mínimo de Stock.
        

#### **8. Pestaña: REG_GANADERIA**

- **Basada en:** [[NTR-19.4.1]], [[NTR-19.4.2]], [[NTR-19.4.3]] (se pueden combinar en una o varias pestañas).
    
- **Datos a Registrar:** Censo, Registro de Cría, Producción Diaria (Huevos, Leche), Historial de Salud, Inventario de Subproductos.
    
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **KPI (Número):** "Producción de Huevos (Promedio Diario Última Semana)".
        
    - **KPI (Número):** "Producción de Leche (Promedio Diario Última Semana)".
        
    - **KPI (Alerta):** "Animales en Observación Médica".
        

#### **9. Pestaña: REG_OPERACIONES**

- **Basada en:** [[NTR-19.5.1]] y [[NTR-19.6.1]]
    
- **Datos a Registrar:** Registros de Plagas, Registros de Guardia, Hoja de Horas-Hombre.
    
- **KPIs/Gráficos para el DASHBOARD:**
    
    - **Gráfico (Circular):** "Distribución de Horas-Hombre por Gremio (Última Semana)".
        
    - **KPI (Tabla Resumen):** "Alertas de Seguridad Recientes" (extraídas del registro de guardia).
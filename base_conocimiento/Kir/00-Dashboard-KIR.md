# 🚨 Dashboard Operacional KIR  
  
## 📚 Protocolos KIR  
  
```dataview  
TABLE  
id as ID,  
titulo as Título,  
estado as Estado,  
nivel_criticidad as Criticidad  
FROM "Plan de Supervivencia Final copia/Kir"  
WHERE startswith(id,"KIR-")  
SORT id ASC  
```

---
## Procedimientos NPE

```dataview  
TABLE  
id as ID,  
titulo as Título,  
estado as Estado  
FROM "Plan de Supervivencia Final copia/Kir"  
WHERE startswith(id,"NPE-KIR")  
SORT id ASC  
```

---
Técnicas Avanzadas NTA

```dataview  
TABLE  
id as ID,  
titulo as Título,  
complejidad as Complejidad  
FROM "Plan de Supervivencia Final copia/Kir"  
WHERE startswith(id,"NTA-KIR")  
SORT id ASC  
```

---
Referencias Técnicas NTR

```dataview  
TABLE  
id as ID,  
titulo as Título  
FROM "Plan de Supervivencia Final copia/Kir"  
WHERE startswith(id,"NTR-KIR")  
SORT id ASC  
```

---

## 🚨 Protocolos Vitales  
  
```dataview  
TABLE  
id as ID,  
titulo as Título  
FROM "Plan de Supervivencia Final copia/Kir"  
WHERE nivel_criticidad = "VITAL"  
SORT id ASC  
```

---

```dataview  
TABLE  
conexiones.hijas  
FROM "Plan de Supervivencia Final copia/Kir"  
WHERE id = "KIR-01"  
```

---
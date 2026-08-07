from pathlib import Path

datos = {
    "titulo": "FILTRO RÚSTICO DE ARENA, CARBÓN, GRAVA Y TELA",

    "capas": [
        ("grava gruesa", "#8b8b8b"),
        ("grava fina", "#aaaaaa"),
        ("arena limpia", "#d8c08d"),
        ("carbón vegetal", "#222222"),
        ("tela limpia", "#f0f0f0")
    ],

    "entrada": "agua turbia",
    "salida": "agua filtrada",

    "advertencias": [
        "descartar primer flujo",
        "filtrar no desinfecta",
        "hervir después"
    ]
}

ancho = 800
alto = 1000

svg = []

svg.append(
f'''
<svg xmlns="http://www.w3.org/2000/svg"
width="{ancho}"
height="{alto}">
'''
)

svg.append("""
<style>
text{
font-family:Arial;
}
.titulo{
font-size:26px;
font-weight:bold;
}
.label{
font-size:16px;
}
.warning{
fill:red;
font-size:15px;
font-weight:bold;
}
</style>
""")

svg.append(
f'''
<text x="40" y="50"
class="titulo">
{datos["titulo"]}
</text>
'''
)

x = 250
y = 120
w = 250
h_total = 500

svg.append(
f'''
<rect
x="{x}"
y="{y}"
width="{w}"
height="{h_total}"
fill="none"
stroke="black"
stroke-width="4"/>
'''
)

altura_capa = h_total / len(datos["capas"])

for i, (nombre,color) in enumerate(datos["capas"]):

    yy = y + i*altura_capa

    svg.append(
    f'''
    <rect
    x="{x}"
    y="{yy}"
    width="{w}"
    height="{altura_capa}"
    fill="{color}"/>
    '''
    )

    svg.append(
    f'''
    <text
    x="{x+w+30}"
    y="{yy+30}"
    class="label">
    {nombre}
    </text>
    '''
    )

svg.append(
f'''
<text x="{x+50}" y="{y-20}">
↓ {datos["entrada"]}
</text>
'''
)

svg.append(
f'''
<text x="{x+40}" y="{y+h_total+60}">
↓ {datos["salida"]}
</text>
'''
)

wy = 700

for aviso in datos["advertencias"]:

    svg.append(
    f'''
    <text
    x="50"
    y="{wy}"
    class="warning">
    ⚠ {aviso}
    </text>
    '''
    )

    wy += 40

svg.append("</svg>")

svg = "\n".join(svg)

Path(
    "filtro_rustico.svg"
).write_text(
    svg,
    encoding="utf-8"
)

print(
    "SVG generado: filtro_rustico.svg"
)
#!/usr/bin/env python3
# Script to fix the informe.tex remaining TBD sections

with open('C:\\Users\\juand\\Desktop\\parcial\\informe.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the Pareto figure section (4.5) - the caption with TBD
old_pareto2 = r"""\caption*{\small Figura 4: Pareto costo/1M vs. tok/s. \TBD{Datos de costos.xlsx + métricas reales.}}"""
new_pareto2 = r"""\caption*{\small Figura 4: Pareto costo/1M vs. tok/s. Datos de `collect.py` + estimación de energía COP 800/kWh.}"""

if old_pareto2 in content:
    content = content.replace(old_pareto2, new_pareto2)
    print("Pareto caption replaced successfully")
else:
    print("Pareto caption not found - checking...")
    # Debug: find what's around line 394
    idx = content.find("Figura 4: Pareto")
    if idx >= 0:
        print("Found 'Figura 4: Pareto' at index", idx)
        print("Context:", repr(content[idx:idx+100]))

with open('C:\\Users\\juand\\Desktop\\parcial\\informe.tex', 'w', encoding='utf-8') as f:
    f.write(content)
print("File written")
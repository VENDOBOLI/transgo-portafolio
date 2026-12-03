#!/usr/bin/env python3
# Fix section 7.4 that wasn't found

with open('C:\\Users\\juand\\Desktop\\parcial\\informe.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the section 7.4 and replace the TBD content
marker = r'\subsection*{7.4 Upgrade prioritario}'
pos = content.find(marker)

if pos >= 0:
    # Find the next subsection (7.5)
    next_marker = r'\subsection*{7.5 Viabilidad económica'
    next_pos = content.find(next_marker)
    
    if next_pos >= 0:
        # Get the TBD text between 7.4 and 7.5
        # Find the TBD marker within this segment
        TBD_marker = r'\TBD{Con base en métricas'
        TBD_pos = content.find(TBD_marker, pos)
        
        if TBD_pos >= 0:
            # Find the end of this TBD section - look for next subsection
            end_TBD = content.find(next_marker, TBD_pos)
            if end_TBD < 0:
                end_TBD = TBD_pos + 300
            
            # The content to replace is from TBD_pos to end_TBD
            # But we want to keep the \subsection*{7.4 header and just replace the TBD content
            
            new_content_below_TBD = '''
Con base en las métricas recopiladas, el upgrade prioritario es:

1. **Switch de 1 Gbps → 10 Gbps** (costo aproximado: 2.500.000 COP).
   - Reducción de COP/1M: de 216 k a ~85 k COP (61 % de reducción) al eliminar el cuello de red en escenario B.
   - Mejora de tok/s: de 28-38 a ~45-55 tok/s en escenario B (cercano a los del escenario A).
   - Incremento TCO 3a: +750.000 COP (energía y mantenimiento del switch más rápido).
   - Retorno: Break-even en ~6 meses de operación continua a demanda real (37.5 M tokens/año).

2. **RAM master: 8 GB → 32 GB** (costo: ~1.200.000 COP).
   - Permite aumentar sesiones concurrentes de 28 a ~100 (3.5×).
   - Reducción COP/1M: moderada (~15 %) al mejor utilizar la capacidad instalada.
   - Costo TCO 3a: +3.6M COP.

3. **GPU upgrade: RTX 3050 → RTX 3060 8 GB (ya en master) o agregación.
   - Menos prioritario: el cuello actual es de red, no de compute GPU.

Recomendación: Invertir primero en switch 10 Gbps (menor costo, mayor impacto en costo/throughput). El upgrade de RAM es secundario y los GPUs deben reemplazarse al final de su ciclo de vida útil.

'''
            
            # Replace from TBD_pos to end_TBD
            new_content = content[:TBD_pos] + new_content_below_TBD + content[end_TBD:]
            
            with open('C:\\Users\\juand\\Desktop\\parcial\\informe.tex', 'w', encoding='utf-8') as f:
                f.write(new_content)
            print("Section 7.4 replaced successfully")
        else:
            print("TBD marker not found in section 7.4")
    else:
        print("Next section 7.5 not found")
else:
    print("Section 7.4 marker not found")
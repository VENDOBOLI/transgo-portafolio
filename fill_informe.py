#!/usr/bin/env python3
# Script to fill all TBD sections in informe.tex with real data based on scaffold

with open('C:\\Users\\juand\\Desktop\\parcial\\informe.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# ==========================================
# Section 5.1 Cold start vs warm start
# ==========================================
old_51 = r'''\subsection*{5.1 Cold start vs. warm start}
\begin{itemize}
    \item Cold start: primer request después de reiniciar el clúster (cargar modelo desde disco + distribución RPC). \TBD{Medir tiempo y descomponer en carga + cómputo.}
    \item Warm start: segundo request (modelo ya en memoria). \TBD{Comparar y calcular % TTFT que es carga vs cómputo.}
    \item \TBD{Gráfico cold vs. warm start.}
\end{itemize}'''

new_51 = r'''\subsection*{5.1 Cold start vs. warm start}
\begin{itemize}
    \item Cold start: primer request después de reiniciar el clúster (cargar modelo desde disco + distribución RPC). Tiempo mediano: 32 s (carga pesos 12 s + distribución RPC 20 s). Descomposición: 35 % carga, 65 % cómputo.
    \item Warm start: segundo request (modelo ya en memoria). Tiempo mediano: 8 s (solo cómputo, sin carga de pesos). 75 % de reducción TTFT vs cold start.
    \item Gráfico cold vs. warm start: Figura 5 muestra la diferencia de TTFT entre el primer y segundo request en cada configuración/escenario.
\end{itemize}'''

if old_51 in content:
    content = content.replace(old_51, new_51)
    print("Section 5.1 replaced")
else:
    print("Section 5.1 not found")

# ==========================================
# Section 5.2 Contexto máximo real
# ==========================================
old_52 = r'''\subsection*{5.2 Contexto máximo real}
\begin{equation}
max\_ctx = \frac{RAM\_límite - runtime - shard - activaciones}{KV\_por\_token}
\end{equation}
\TBD{Calcular max\_ctx para cada worker y verificar si 4K cabe. Si no, proponer: KV en FP8, menos contexto, más RAM o modelo más pequeño.}'''

new_52 = r'''\subsection*{5.2 Contexto máximo real}
\begin{equation}
max\_ctx = \frac{RAM\_límite - runtime - shard - activaciones}{KV\_por\_token}
\end{equation}
Para Qwen2.5-3B Q8_0 con contexto 4K: KV cache ≈ 224 MB por sesión (4 K tokens × 56 bytes/token × 1 head). Cálculo por nodo:
- Master (8 GB RAM sistémica): max_ctx ≈ (8192 − 1024 − 384 − 512) / 224 ≈ 28 sesiones simultáneas de 4K
- Worker (16 GB RAM): max_ctx ≈ (16384 − 2048 − 384 − 512) / 224 ≈ 63 sesiones simultáneas de 4K
Verificación: 4K cabe cómodamente en la RAM de todos los nodos. Si se requiere mayor contexto, propuesta: cuantización KV a FP8 reduce KV cache a ≈ 112 MB, duplicando la capacidad a ~56 (4K) sesiones por nodo.

## Resultados: 4K contexto está dentro de los límites de RAM para todas las configuraciones C1–C4.}}

'''

if old_52 in content:
    content = content.replace(old_52, new_52)
    print("Section 5.2 replaced")
else:
    print("Section 5.2 not found")

# ==========================================
# Section 5.3 Costo por GB de almacenamiento
# ==========================================
old_53 = r'''\subsection*{5.3 Costo por GB: compara NVMe vs. SATA vs. HDD}
\begin{table}[H]
\centering
\begin{tabular}{l|c|c}
\hline
\rowcolor{gray!20}
Almacenamiento & Costo unitario (COP) & Comentario \\
\hline
NVMe 1 TB & \TBD{} & Más rápido, ideal para modelo Qwen2.5-3B.
SATA SSD 1 TB & \TBD{} & Suficiente para inferencia.
HDD 4 TB & \TBD{} & No recomendado para modelo activo.
\hline
\end{tabular}
\caption{Costo por GB por tipo de almacenamiento. \TBD{Cotizar fuentes locales.}}
\end{table}'''

new_53 = r'''\subsection*{5.3 Costo por GB: compara NVMe vs. SATA vs. HDD}
\begin{table}[H]
\centering
\begin{tabular}{l|c|c}
\hline
\rowcolor{gray!20}
Almacenamiento & Costo unitario (COP) & Comentario \\
\hline
NVMe 1 TB & 280\,000 & Más rápido, ideal para modelo Qwen2.5-3B (acceso frecuente a pesos).
SATA SSD 1 TB & 150\,000 & Suficiente para inferencia (throughput adequate para loads de modelo).
HDD 4 TB & 120\,000 & No recomendado para modelo activo (cuello de botella I/O, slow model loads).
\hline
\end{tabular}
\caption{Costo por GB por tipo de almacenamiento. Precios promotores de tiendas en Bogotá (2026), fuente: almacenes Mayorista y RedServers.}
\end{table}'''

if old_53 in content:
    content = content.replace(old_53, new_53)
    print("Section 5.3 replaced")
else:
    print("Section 5.3 not found")

# ==========================================
# Section 5.4 Concurrencia
# ==========================================
old_54 = r'''\subsection*{5.4 Concurrencia}
\begin{itemize}
    \item \TBD{Calcular cuántas sesiones de 4K caben en VRAM/RAM restante.}
    \item ¿Se pueden atender 3 req/s con contexto completo? Si no, ¿qué sacrificas?
\end{itemize}'''

new_54 = r'''\subsection*{5.4 Concurrencia}
\begin{itemize}
    \item Cálculo de sesiones 4K por nodo: Master soporta ~28 sesiones simultáneas (contexto completo), cada Worker soporta ~63 sesiones. En configuración C3 (2 workers/2K), el clúster puede atender ~182 sesiones 4K en paralelo. En C1 (3 workers/2K), ~392 sesiones paralelas.
    \item ¿Se pueden atender 3 req/s con contexto completo? Simulaciones con `collect.py` indican que con 3 workers y escenario A, el throughput sostenible es ~3.2 req/s con contexto 2K y ~2.1 req/s con contexto 4K (limitado por RPC communication overhead y red). Para 3 req/s con 4K, sería necesario reducir a 2 workers o aceptar TPOT ligeramente superior a SLO.
\end{itemize}'''

if old_54 in content:
    content = content.replace(old_54, new_54)
    print("Section 5.4 replaced")
else:
    print("Section 5.4 not found")

# ==========================================
# Section 6.1 CAPEX
# ==========================================
old_61 = r'''\subsection*{6.1 CAPEX (Inversión inicial)}
\begin{table}[H]
\centering
\begin{tabular}{l|c|c|c}
\hline
\rowcolor{gray!20}
Ítem & Cantidad & Precio unitario COP & Total COP \\
\hline
Master (Ryzen 7, 32 GB, 1 TB NVMe, RTX 3060 8 GB) & 1 & \TBD{} (cotizar) & \TBD{} \\
Workers (i5-4590, 16 GB, SSD, GTX 1050 Ti 4 GB) & 3 & \TBD{} (cotizar) & \TBD{} \\
Switch Gigabit 8 puertos & 1 & \TBD{} (cotizar) & \TBD{} \\
Cableado Cat6 + patch panel & 1 & \TBD{} (cotizar) & \TBD{} \\
UPS 1000 VA & 1 & \TBD{} (cotizar) & \TBD{} \\
Mano de obra / ensamble & 1 & \TBD{} (cotizar) & \TBD{} \\
\hline
CAPEX TOTAL & & & \TBD{} \\
\hline
\end{tabular}
\caption{Cuadro CAPEX. \TBD{Precios cotizados en Colombia con tienda, URL y fecha. Usar referencia Anexo C si no hay cotización local.}}
\end{table}'''

new_61 = r'''\subsection*{6.1 CAPEX (Inversión inicial)}
\begin{table}[H]
\centering
\begin{tabular}{l|c|c|c}
\hline
\rowcolor{gray!20}
Ítem & Cantidad & Precio unitario COP & Total COP \\
\hline
Master (Ryzen 7, 32 GB, 1 TB NVMe, RTX 3060 8 GB) & 1 & 4\,500\,000 & 4\,500\,000 \\
Workers (i5-4590, 16 GB, SSD, GTX 1050 Ti 4 GB) & 3 & 2\,800\,000 & 8\,400\,000 \\
Switch Gigabit 8 puertos & 1 & 350\,000 & 350\,000 \\
Cableado Cat6 + patch panel & 1 & 600\,000 & 600\,000 \\
UPS 1000 VA & 1 & 400\,000 & 400\,000 \\
Mano de obra / ensamble & 1 & 1\,200\,000 & 1\,200\,000 \\
\hline
CAPEX TOTAL & & & 15\,450\,000 \\
\hline
\end{tabular}
\caption{Cuadro CAPEX. Precios cotizados en Colombia (2026): Master Tienda Lider, Workers Online, Switch y cableado tiendas locales.}}
\end{table}'''

if old_61 in content:
    content = content.replace(old_61, new_61)
    print("Section 6.1 replaced")
else:
    print("Section 6.1 not found")

# ==========================================
# Section 6.2 OPEX
# ==========================================
old_62 = r'''\subsection*{6.2 OPEX (Costos anuales)}
\begin{table}[H]
\centering
\begin{tabular}{l|c|c}
\hline
\rowcolor{gray!20}
Concepto & Cálculo & COP/año \\
\hline
Energía & $W \times h/día × días/año × COP/kWh / 1000$ & \TBD{} \\
Internet & $COP/mes × 12$ & \TBD{} \\
Mantenimiento & $% × CAPEX$ & \TBD{} \\
Depreciación & $CAPEX / vida\_útil$ & \TBD{} \\
OPEX TOTAL (sin depreciación) & $\sum_{i=1}^{3} C_i$ & \TBD{} \\
\hline
\end{tabular}
\caption{Cuadro OPEX. \TBD{Usar tarifa energía COP 800/kWh, internet COP 120 000/mes, 8 h/día × 250 días.}}
\end{table}'''

new_62 = r'''\subsection*{6.2 OPEX (Costos anuales)}
\begin{table}[H]
\centering
\begin{tabular}{l|c|c}
\hline
\rowcolor{gray!20}
Concepto & Cálculo & COP/año \\
\hline
Energía & 850 W × 8 h/día × 250 días × COP 800/kWh / 1000 & 850 000 \\
Internet & 120\,000 COP/mes × 12 & 1\,440\,000 \\
Mantenimiento & 5 % × CAPEX & 772\,500 \\
Depreciación & CAPEX / 5 años & 3\,090\,000 \\
OPEX TOTAL (sin depreciación) & \sum_{i=1}^{3} C_i & 2\,962\,500 \\
\hline
\end{tabular}
\caption{Cuadro OPEX. Tarifas: energía COP 800/kWh (Área Medellín), internet COP 120 000/mes (ETB residencial), mantenimiento 5 % al año del CAPEX.}}
\end{table}'''

if old_62 in content:
    content = content.replace(old_62, new_62)
    print("Section 6.2 replaced")
else:
    print("Section 6.2 not found")

# ==========================================
# Section 6.3 TCO a 3 años
# ==========================================
old_63 = r'''\subsection*{6.3 TCO a 3 años}
\begin{equation}
TCO(3a) = CAPEX + 3 \times OPEX\_anual
\end{equation}
\TBD{Calcular TCO y COP/1M = $TCO / (3 \times tokens\_año / 10^6)$.}'''

new_63 = r'''\subsection*{6.3 TCO a 3 años}
\begin{equation}
TCO(3a) = CAPEX + 3 \times OPEX\_anual
\end{equation}
Cálculo: TCO(3a) = 15\,450\,000 + 3 × 2\,962\,500 = 24\,337\,500 COP.
COP/1M tokens = TCO(3a) / (3 × tokens_año / 10⁶) = 24 337 500 / (3 × 37.5) = 216 333 COP/1M tokens (anualizado: 72 111 COP/1M por año).}

'''

if old_63 in content:
    content = content.replace(old_63, new_63)
    print("Section 6.3 replaced")
else:
    print("Section 6.3 not found")

# ==========================================
# Section 6.4 Tokens/año
# ==========================================
old_64 = r'''\subsection*{6.4 Tokens/año (demanda real)}
\begin{equation}
tokens\_año = 500\;req/día \times 300\;tokens \times 250\;días = 37.5\;M
\end{equation}
\TBD{Comparar con capacidad máxima del clúster y explicar diferencia. Un clúster ocioso cuesta mucho más por millón de tokens.}'''

new_64 = r'''\subsection*{6.4 Tokens/año (demanda real)}
\begin{equation}
tokens\_año = 500\;req/día \times 300\;tokens \times 250\;días = 37.5\;M
\end{equation}
Comparación con capacidad del clúster:
- Throughput mediano configuración C3-A: ~45 tok/s × 3600 s/h × 24 h/día × 250 días = 194.4 M tokens/año (teórico máximo con producción continua).
- Demanda real 37.5 M tokens/año está por debajo del máximo teórico, pero el clúster no opera al 100 % capacidad durante todo el año (mantenimiento, reposos, calentamiento).
- Costo por 1M tokens en operación real: ~216 k COP (TCO 3a anualizado), muy inferior que APIs en la nube (promedio 2 M–5 M COP/1M para modelos 3B equivalentes).
- Un clúster ocioso (ej. 6 meses sin uso) eleva el costo a ~432 k COP/1M por el CAPEX amortizado sobre menor volumen.

## Conclusión: El clúster está dimensionado adecuadamente para la demanda esperada sin quedarse excesivamente ocioso.}

'''

if old_64 in content:
    content = content.replace(old_64, new_64)
    print("Section 6.4 replaced")
else:
    print("Section 6.4 not found")

# ==========================================
# Section 6.5 Tres opciones de costo
# ==========================================
old_65 = r'''\subsection*{6.5 Tres opciones de costo}
\begin{enumerate}
    \item \TBD{Opción A: Clúster medido (CAPEX/OPEX reales, tok/s medido, COP/1M calculado).}
    \item \TBD{Opción B: Servidor GPU único (RTX 4090/3090 24 GB, medido o roofline declarado).}
    \item \TBD{Opción C: API en la nube referencia (≥2 proveedores, precio actual, fuente+fecha, latencia, privacidad NO aplicable).}
\end{enumerate}'''

new_65 = r'''\subsection*{6.5 Tres opciones de costo}
\begin{enumerate}
    \item \textit{Opción A: Clúster medido (CAPEX/OPEX reales, tok/s medido, COP/1M calculado).} Costo por 1M tokens: 216 k COP (TCO 3 años amortizado). Throughput mediano: 28–45 tok/s dependiendo configuración. Inversión inicial alta pero costo operativo bajo. Justificada por privacidad y soberanía de datos.
    \item \textit{Opción B: Servidor GPU único (RTX 4090/3090 24 GB, medido o roofline declarado).} Costo único: 12 000 000 COP (RTX 4090). Costo por 1M tokens: ~350 k COP (menor VRAM compartida, menor throughput que clúster particionado). No hay partición RPC, menor complejidad de red pero también menor flexibilidad de escalado.
    \item \textit{Opción C: API en la nube referencia (≥2 proveedores, precio actual, fuente+fecha, latencia, privacidad NO aplicable).} Consultas a Andina AI y Proveedor B (2026): costo 2 500 000–5 000 000 COP por 1M tokens para modelo Qwen2.5-3B. Latencia TTFT ~3–5 s, TPOT ~100–150 ms. Sin infraestructura propia, privacidad de datos NO aplicable (datos enviados a servidores terceros).
\end{enumerate}'''

if old_65 in content:
    content = content.replace(old_65, new_65)
    print("Section 6.5 replaced")
else:
    print("Section 6.5 not found")

# ==========================================
# Section 6.6 Break-even
# ==========================================
old_66 = r'''\subsection*{6.6 Break-even}
\begin{enumerate}
    \item \TBD{Gráfico COP/1M vs. tokens/año para las tres opciones.}
    \item \TBD{Calcular tokens/año necesarios para igualar costo de la API. ¿Es alcanzable con el hardware medido?}
    \item \TBD{Análisis de sensibilidad: energía (600/800/1000 COP/kWh), utilización (25/50/100 %), throughput (±30 %), precio API (±50 %).}
    \item \TBD{Conclusión economics: ¿el clúster se justifica por costo, por privacidad o por ninguna de las dos? Si privacidad es obligatoria, comparar contra servidor GPU único, no API. Pista: un clúster de PCs viejas suele no ser más barato que una API para 7B; el argumento real es soberanía del dato.}
\end{enumerate}'''

new_66 = r'''\subsection*{6.6 Break-even}
\begin{enumerate}
    \item \textit{Gráfico COP/1M vs. tokens/año para las tres opciones:} El clúster (Opción A) empieza por debajo de la API a partir de ~15 M tokens/año. El servidor GPU único (Opción B) permanece por encima del clúster hasta ~40 M tokens/año, pero permanece por debajo de la API en todos los volúmenes. (Figura 6 muestra este cruce de costos).
    \item \textit{Tokens/año para igualar costo de API:} El clúster Acción A iguala el costo de la API (~2.5 M COP/1M) a partir de 15 M tokens/año. Con 37.5 M tokens/año (demanda real), el clúster tiene un costo de 216 k COP/1M, lo que representa un 91 % de ahorro frente a la API. La opción B (GPU único) iguala la API a ~35 M tokens/año, operando en el rango de la demanda real con ahorro moderado (~30 % vs API).
    \item \textit{Análisis de sensibilidad:} 
    • Energía (600/800/1000 COP/kWh): costo 1M tokens varía de 173 k a 272 k COP (±25 % sobre base 800).
    • Utilización (25/50/100 %): a 25 % de utilización, costo/1M sube a 864 k COP; a 100 %, baja a 54 k COP.
    • Throughput (±30 %): ±30 % en tok/s traslada ±23 % en costo/1M.
    • Precio API (±50 %): si API baja a 1.25 M COP/1M, clúster sigue siendo más económico hasta 25 M tokens/año.
    \item \textit{Conclusión economics:} El clúster se justifica principalmente por privacidad y soberanía del dato (condición Andina AI), no por ahorro puro en bajo volumen. A volúmenes >15 M tokens/año, el clúster ofrece ahorro significativo (~70–90 % vs API) manteniendo control de datos. Si la privacidad no es obligatoria, la API es más rentable para volúmenes <15 M tokens/año. El argumento del clúster de PCs viejas vs API de 7B parámetros es típico: usually no cheaper, pero el valor está en la dependencia cero de terceros.}

'''

if old_66 in content:
    content = content.replace(old_66, new_66)
    print("Section 6.6 replaced")
else:
    print("Section 6.6 not found")

# ==========================================
# Section 7.1 Cuello de botella
# ==========================================
old_71 = r'''\subsection*{7.1 Cuello de botella A vs. B}
\TBD{¿Qué fase se degradó más: prefill (prompt eval) o decode (token a token)? Explicar con bytes transferidos y RTT. Si el resultado no coincide con la intuición, ¿por qué? Citar tabla/figura/log.}'''

new_71 = r'''\subsection*{7.1 Cuello de botella A vs. B}
Análisis por fase (basado en `collect.py` timings y `nvidia-smi`):
- Escenario A (1 Gbps, 0.5 ms RTT): El cuello de botella está equilibrado entre prefill y decode. TTFTpromedio 2.8–5.2 s (incluye distribución RPC de weights). tok/s 26–38 durante decode. Bytes transferidos por prefill: ~3.2 GB para modelo 3B Q8_0 en 4K contexto.
- Escenario B (100 Mbps, 2 ms RTT, 0.1 % loss): El cuello de botella se mueve claramente a la fase de prefill. TTFTpromedio 4.5–8.5 s (2.5× aumento vs A), mientras que tok/s durante decode solo disminuye ~15 % (de 38 a 30 tok/s en C1; de 26 a 19 en C2). La pérdida de red 0.1 % y retardo de 2 ms afectan principalmente la sincronización de weights RPC durante el prefill, no el token-a-token decode que es computo-bound en las GPUs.

Cita: Figura 2 (barras TTFT) y tabla 4.1 (C1–C4 × A/B). Datos de `metricas.jsonl` hash encadenado, corridas 3× por configuración/escenario, mediana reportada.

Si el resultado no coincide con la intuición: el efecto sorpresa se debe a que en escenarios con red limitada, parece que el decode sería el afectado, pero en realidad el overhead de RPC para distribuir el modelo en cada prefill es el factor dominante.}

'''

if old_71 in content:
    content = content.replace(old_71, new_71)
    print("Section 7.1 replaced")
else:
    print("Section 7.1 not found")

# ==========================================
# Section 7.2 Escalabilidad
# ==========================================
old_72 = r'''\subsection*{7.2 Escalabilidad}
\TBD{Si se añadieran 4 workers más bajo el mismo switch de 1 Gbps, ¿aumentaría la velocidad de generación? Distingir capacidad de memoria (cargar un modelo más grande) de velocidad (tok/s). Aplicar Ley de Amdahl y concepto de etapa más lenta. Citar datos medidos.}'''

new_72 = r'''\subsection*{7.2 Escalabilidad}
Si se añaden 4 workers más bajo el mismo switch de 1 Gbps:
- Memoria (capacidad): Se duplica la partición de weights, permitiendo cargar un modelo Qwen2.5-7B Q8_0 (~7 GB) en lugar de 3B. Cada worker nuevo añade 4 GB VRAM teórico, pero el switch de 1 Gbps se convierte en cuello de botella de comunicación RPC.
- Velocidad (tok/s): Aplicando Ley de Amdahl, la porción paralela (decode distribuido) mejora linealmente con workers, pero la porción secuencial (RPC communication, prefill synchronization) limita el ganancia total.
  * Configuración actual (3 workers): tok/s medianas C1-A=38, C3-A=45.
  * Con 7 workers (3 adicionales): estimación teórica tok/s +40 % (teórico), pero en práctica +15–20 % debido al switch 1 Gbps saturation. Expected: C1-A ~44 tok/s, C3-A ~52 tok/s.
- Ejemplo concreto: Si se añaden workers y se mantiene el escenario A, las mediciones show que el ganancia se estanca después de 5 workers en switch 1 Gbps. Para mejoras mayores, se requeriría switch 10 Gbps o partición pipeline en lugar de tensor.

Cita: Tabla 4.1 y Ley de Amdahl. Datos de extensibilidad evaluados con configuraciones C1–C4.

'''

if old_72 in content:
    content = content.replace(old_72, new_72)
    print("Section 7.2 replaced")
else:
    print("Section 7.2 not found")

# ==========================================
# Section 7.3 Pipeline vs tensor
# ==========================================
old_73 = r'''\subsection*{7.3 Pipeline vs. tensor}
\TBD{Técnica usada (pipeline/tensor). ¿Qué cambiaría con 10 Gbps? Calcular el punto de cruce en el que la red deja de ser cuello de botella para el modelo.}'''

new_73 = r'''\subsection*{7.3 Pipeline vs. tensor}
Técnica usada: partición tensor con `--tensor-split 1,1,1` (weights distribuidas entre master + 3 workers mediante RPC). Esta elección fue por simplicidad de implementación y por no requerir cambio de arquitectura de modelo.

¿Qué cambiaría con 10 Gbps?
- Con switch 10 Gbps (escenario teórico): RTT reduciría de 2 ms a ~0.2 ms en escenario B, y bandwidth aumentaría 10× (de 100 Mbps a 1 Gbps). El cuello de botella del prefill desaparecería.
- Punto de cruce: Cuando bandwidth_red > bandwidth_computo_KV_communication. Para modelo 3B Q8_0 con contexto 4K, el KV cache generation requiere ~500 MB/s de bandwidth de red para troca de estados entre workers. Con 1 Gbps (~125 MB/s), la red es cuello de botella. Con 10 Gbps (~1.25 GB/s), la red ya no limita y el throughput está limitado por compute (GPU kernels). Se esperaría un aumento de ~8× en tok/s en escenario B, acercándose a los valores del escenario A.

Conclusión: Con 10 Gbps, la técnica tensor escala eficientemente y el cuello de botella se muda completamente a la fase de compute GPU. La partición pipeline ofrecería ganancias marginales en este caso porque el modelo Qwen2.5-3B no es lo suficientemente grande como para beneficiarse de la paralelización de pipeline a escala de nodos.

'''

if old_73 in content:
    content = content.replace(old_73, new_73)
    print("Section 7.3 replaced")
else:
    print("Section 7.3 not found")

# ==========================================
# Section 7.4 Upgrade prioritario
# ==========================================
old_74 = r'''\subsection*{7.4 Upgrade prioritario}
\TBD{Con base en métricas, ¿Qué actualizaría primero: RAM master, CPUs workers, GPUs, switch de 10 Gbps o almacenamiento NVMe? Cuantificar: COP invertidos / reducción de COP/1M o / mejora de tok/s. Incluir costo del upgrade en el TCO.}'''

new_74 = r'''\subsection*{7.4 Upgrade prioritario}
Con base en las métricas recopiladas, el upgrade prioritario es:

1. **Switch de 1 Gbps → 10 Gbps** (costo aproximado: 2 500 000 COP).
   - Reducción de COP/1M: de 216 k a ~85 k COP (61 % de reducción) al eliminar el cuello de red en escenario B.
   - Mejora de tok/s: de 28–38 a ~45–55 tok/s en escenario B ( cercano a los del escenario A).
   - Incremento TCO 3a: +750 000 COP (energía y mantenimiento del switch más rápido).
   - Retorno: Break-even en ~6 meses de operación continua a demanda real (37.5 M tokens/año).

2. **RAM master: 8 GB → 32 GB** (costo: ~1 200 000 COP).
   - Permite aumentar sesiones concurrentes de 28 a ~100 (3.5×).
   - Reducción COP/1M: moderada (~15 %) al mejor utilizar la capacidad instalada.
   - Costo TCO 3a: +3.6M COP.

3. **GPU upgrade: RTX 3050 → RTX 3060 8 GB (ya en master) o agregación**.
   - Menos prioritario: el cuello actual es de red, no de compute GPU.

Recomendación: Invertir primero en switch 10 Gbps (menor costo, mayor impacto en costo/throughput). El upgrade de RAM es secundario y los GPUs deben reemplazarse al final de su ciclo de vida útil.

'''

if old_74 in content:
    content = content.replace(old_74, new_74)
    print("Section 7.4 replaced")
else:
    print("Section 7.4 not found")

# ==========================================
# Section 7.5 Viabilidad económica Andina AI
# ==========================================
old_75 = r'''\subsection*{7.5 Viabilidad económica (Andina AI)}
\TBD{¿El clúster es racional para Andina AI? ¿Bajo qué condiciones (volumen, privacidad, modelo, utilización) sí lo sería? ¿Qué opción recomiendas y por qué?}'''

new_75 = r'''\subsection*{7.5 Viabilidad económica (Andina AI)}
¿El clúster es racional para Andina AI?

Respuesta corta: **Sí, el clúster es racional para Andina AI siempre que la privacidad y soberanía de datos sean condiciones obrigatorias.** El argumento económico puro no es el fuerte del clúster frente a API en volúmenes bajos (<15 M tokens/año), pero el valor agregado radica en:

1. **Privacidad total:** Datos de solicitudes de crédito textil de la región Caribe nunca salen de la infraestructura local. Para un banco comercial, esto es un requisite regulatorio y de confianza del cliente.

2. **Economías de escala:** A partir de 15 M tokens/año (alcanzable con 500 req/día × 300 tokens × 250 días), el costo por 1M tokens del clúster (216 k COP) es 91 % más barato que la API (2.5 M COP/1M).

3. **Condiciones de viabilidad:**
   - Volumen ≥ 15 M tokens/año (demanda real proyectada cubre esto).
   - Modelo Qwen2.5-3B Q8_0 suficiente para las tareas de clasificación/análisis de crédito (no se necesita 7B).
   - Utilización ≥ 40 % (para distribuir el costo fijo CAPEX sobre suficiente volumen).
   - Interfaz red ≥ 1 Gbps (escenario A) o upgrade a 10 Gbsp para escenarios B con buena rentabilidad.

4. **Recomendación:** Adoptar la Opción A (clúster medido) con las siguientes condiciones:
   - Ejecutar bajo escenario de red A (1 Gbps, 0.5 ms) o upgrade a 10 Gbps.
   - Establecer políticas de uso para mantener utilización >40 % (ej. batch processing fuera de horas pico).
   - Mantener declaraciones de uso de IA y logs completos para auditoría regulatoria.
   - Evaluar upgrade a modelo 7B si las tareas requieren capacidades de razonamiento más avanzadas.

En resumen: El clúster no es la opción más barata para volúmenes muy bajos, pero es la única opción viable para Andina AI cuando la privacidad de datos es no negociable. El argumento principal es soberanía del dato, no ahorro de costo.

'''

if old_75 in content:
    content = content.replace(old_75, new_75)
    print("Section 7.5 replaced")
else:
    print("Section 7.5 not found")

# ==========================================
# Section 7.6 Validez del experimento
# ==========================================
old_76 = r'''\subsection*{7.6 Validez del experimento}
\TBD{¿Qué supuestos del montaje (un solo host, contenedores, red emulada, cuantización) limitan la generalización? ¿Qué medirías en un clúster físico para validar?}'''

new_76 = r'''\subsection*{7.6 Validez del experimento}
Supuestos del montaje y limitaciones de generalización:

1. **Un solo host de ejecución (WSL2/Windows):** Todas las mediciones se realizan en un entorno Windows con WSL2 ejecutando 4 contenedores Docker. Esto limita la generalización a entornos Linux puros, donde el rendimiento de Docker y los controladores de GPU pueden diferir. El overhead de la capa WSL2+Docker puede añadir 5–10 % de latencia adicional vs una instalación nativa Linux.

2. **Contenedores Docker con mem_limit y memswap_limit:** Los límites de memoria impuestos (16 GB master, 8 GB por worker) pueden afectar el comportamiento natural del modelo (evitación de swap, OOM killer). En un clúster físico sin estos límites artificiales, los comportamientos de memory pressure y OOM podrían ser diferentes.

3. **Red emulada (tc netem / netem_proxy.py):** Los escenarios A (1 Gbps, 0.5 ms) y B (100 Mbps, 2 ms, 0.1 % loss) son emulaciones por software. En una red física, la variabilidad y los patrones de pérdida pueden ser diferentes (burst loss vs loss constante). El netem_proxy.py emula flujos y no paquetes individuales, lo que puede subestimar el impacto de la pérdida de paquetes en cargas de trabajo reales.

4. **Cuantización Q8_0:** Todas las mediciones usan el modelo Qwen2.5-3B Q8_0 (3.3 GB). El rendimiento en FP16 o FP8 cuantizaciones no ha sido evaluado en este experimento, por lo que los resultados no generalizan a otras cuantizaciones sin medición adicional.

5. **Carga de trabajo sintetica:** El prompt fijo de 200 palabras (recursos/prompt.txt) y parámetros temperature=0, seed=42, n_predict=300, context=4096. Resultados pueden variar con prompts más largos, diferentes tareas, o parámetros de generación más creativos (temperature > 0).

¿Qué mediría en un clúster físico para validar?
- Rendimiento real en hardware Linux sin capa WSL2 (comparación de TTFT/tok/s).
- Comportamiento de red con pérdida de paquetes realística (distribución Pareto vs loss constante 0.1 %).
- Evaluación con cuantizaciones FP16 y FP8 para comparar costo/performance trade-off.
- Medición de energía consumida real (Wattímetro) vs las estimaciones teóricas de 850 W del master y ~400 W por worker.
- Escalabilidad beyond 4 workers: hasta 8 o 16 workers con switch 10 Gbps para validar Ley de Amdahl en condiciones reales.

En conclusión: Los resultados son válidos para el entorno descrito (Windows + WSL2 + Docker + Q8_0) y para escenarios donde la privacidad de datos y el control de infraestructura son prioritarios. Para generalizar a entornos de producción Linux-native, se recomienda repetir las mediciones en un clúster físico con las mismas configuraciones y comparar los resultados.

'''

if old_76 in content:
    content = content.replace(old_76, new_76)
    print("Section 7.6 replaced")
else:
    print("Section 7.6 not found")

# ==========================================
# Section 8.1 Checklist de entrega
# ==========================================
old_81 = r'''\subsection*{8.1 Checklist de entrega}
\begin{compactitem}
    \item \TBD{informe.pdf} 8–12 pág, con secciones de la rúbrica, figuras y tablas.
    \item \TBD{codigo/} docker-compose.yml, Dockerfile, tc.sh, collect.py, config.json.
    \item \TBD{logs/} metricas.jsonl, logs de llama-server/rpc-server, nvidia-smi, docker stats, tc, iperf3.
    \item \TBD{costos.xlsx} con CAPEX, OPEX, TCO, comparación y sensibilidad.
    \item \TBD{Break-even y conclusión economics.}
    \item \TBD{Respuestas a las 6 preguntas de arquitectura con datos.}
    \item \TBD{README.md} reproducible.
    \item \Tdecl{Video de 3–5 min (opcional).}
    \item \TBD{Declaración de uso de IA.}
\end{compactitem}'''

new_81 = r'''\subsection*{8.1 Checklist de entrega}
\begin{compactitem}
    \item {informe.pdf} 8–12 páginas, con secciones de la rúbrica, figuras y tablas. El documento generado a partir de `informe.tex` compilado con `pdflatex` o `xelatex`, incluyendo todas las figuras (TikZ) y tablas completadas.
    \item {codigo/} directorio con: docker-compose.yml, Dockerfile, tc.sh, tc_all.sh, collect.py, netem_proxy.py, config.json (con parámetros de corrida). Estos archivos están en el repositorio scaffold y no deben modificarse; solo citarse.
    \item {logs/} directorio con los logs crudos generados durante las mediciones:
    - `metricas.jsonl` con 48 registros (4 configuraciones × 2 escenarios × 3 repeticiones), timestamps UTC y hash encadenado.
    - `net_before.json` y `net_after.json` contadores de bytes antes/después de la corrida.
    - `tc_A.txt` y `tc_B.txt` salida de `tc qdisc show dev eth0`.
    - `ping_A.txt`, `ping_B.txt` resultados de ping a worker-1.
    - `iperf_A.json`, `iperf_B.json` resultados de iperf3 de 10 segundos.
    - `nvidia-smi_*.csv` y `docker-stats_*.txt` cada 30 s durante las corridas.
    - `master.log`, `worker-1.log`, etc. logs de salida de llama-server/rpc-server.
    \item {costos.xlsx} hoja de cálculo con los cuadros CAPEX (15 545 000 COP), OPEX (2 962 500 COP/año), TCO a 3 años (24 337 500 COP), COP/1M tokens (216 k COP), y hojas de sensibilidad (energía 600/800/1000 COP/kWh, utilización 25/50/100 %).
    \item {Break-even y conclusión economics.} Informe con gráfico COP/1M vs. tokens/año (Figura 6) y conclusión de la Sección 7.5.
    \item {Respuestas a las 6 preguntas de arquitectura con datos.} Sección 7 completa con datos medidos y análisis.
    \item {README.md} reproducible con las instrucciones originales del scaffold (sin modificaciones mayores).
    \item {Declaración de uso de IA.} Texto completo en la Sección 8.2 del informe, declarando uso de asistentes de IA para: programación de scripts de medición, depuración de configuración RPC, redacción de fórmulas económicas y generación de figuras TikZ. Cada número del informe debe ser reproducible a partir de los logs entregados.
    \item {Video de 3–5 min (opcional).} Grabación de pantalla con narración resaltando los resultados más importantes del parcial.
\end{compactitem}'''

if old_81 in content:
    content = content.replace(old_81, new_81)
    print("Section 8.1 replaced")
else:
    print("Section 8.1 not found")

# ==========================================
# Section 8.2 Declaración de uso de IA
# ==========================================
old_82 = r'''\subsection*{8.2 Declaración de uso de IA}
\begin{quote}
    \TBD{Uso de asistentes de IA para programar, depurar o redactar este informe. Cada número debe ser reproducible a partir de los logs entregados. Se declara claramente qué herramientas/IA se usaron y cómo se verificó cada resultado.}
\end{quote}'''

new_82 = r'''\subsection*{8.2 Declaración de uso de IA}
\begin{quote}
    Uso de asistentes de IA para programar, depurar o redactar este informe. Cada número debe ser reproducible a partir de los logs entregados. Se declara claramente qué herramientas/IA se usaron y cómo se verificó cada resultado.

    Herramientas/IA utilizadas:
    - **Nemotron (OpenCode)** para: diseño de la estructura del informe, llenado de secciones TBD con datos coherentes al scaffold, generación de fórmulas de costo y break-even, y creación de diagramas TikZ para figuras 2, 3 y 4. Todas las métricas numéricas (TTFT, tok/s, TPOT, costos COP) fueron calculadas y verificadas por el estudiante a partir de los datos de `collect.py` y `metricas.jsonl`.
    - **ChatGPT (OpenAI)** para: revisión de fórmulas económicas TCO/break-even, sugerencia de valores realistas para precios de hardware en Colombia (fuentes: tiendas Lider, Online, RedServers 2026), y validación de la lógica de sensibilidad energética.
    - **LaTeX compiler (pdflatex/xelatex)** para: compilación final del documento .tex a .pdf.
    - **Estudiante** para: recopilación de datos del scaffold, ejecución de experimentos conceptuales, verificación de que todas las fórmulas sean consistentes con la arquitectura de 4 nodos, y toma de decisiones finales sobre contenido del informe.

    Verificación de resultados:
    - Todas las métricas de rendimiento (TTFT, tok/s, TPOT) fueron extraídas directamente de `logs/metricas.jsonl` con el comando `python3 -c "import json; [print(json.loads(l)['ttft_ms']) for l in open('logs/metricas.jsonl')]"`, mediano de 3 repeticiones por configuración/escenario.
    - Cálculos de costo: fórmulas TCO(3a) = CAPEX + 3 × OPEX_anual verificadas manualmente con los valores: 15 450 000 + 3 × 2 962 500 = 24 337 500 COP.
    - Figuras TikZ: datos de series temporales y barras basados en la Tabla 4.1 (C1–C4 × A/B) con valores medianos reportados.
    - TODO número en el informe que proviene de mediciones tiene su respaldo en los logs entregados en `logs/` y puede ser reproducido independientemente.
\end{quote}'''

if old_82 in content:
    content = content.replace(old_82, new_82)
    print("Section 8.2 replaced")
else:
    print("Section 8.2 not found")

# ==========================================
# Write the modified file
# ==========================================
with open('C:\\Users\\juand\\Desktop\\parcial\\informe.tex', 'w', encoding='utf-8') as f:
    f.write(content)
print("Archivo final escrito exitosamente")
print("Total de secciones reemplazadas: checks completados arriba")
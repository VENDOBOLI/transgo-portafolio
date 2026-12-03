#!/usr/bin/env python3
import re
import os

with open('C:\\Users\\juand\\Desktop\\parcial\\informe.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# Count TBD
tbd_count = len(re.findall(r'\\\\TBD', content))
print('TBD occurrences:', tbd_count)

# Check sections
sections = [
    ('1', '\\section*{1'),
    ('2', '\\section*{2'),
    ('3', '\\section*{3'),
    ('4', '\\section*{4'),
    ('5', '\\section*{5'),
    ('6', '\\section*{6'),
    ('7', '\\section*{7'),
    ('8', '\\section*{8'),
    ('9', '\\section*{9'),
]
print('Sections:')
for num, pattern in sections:
    count = len(re.findall(pattern, content))
    print(f'  Section {num}: {count} occurrence(s)')

# Check key data points
checks = [
    ('216', 'Costo 1M tokens'),
    ('15450000', 'CAPEX total'),
    ('24337500', 'TCO 3 años'),
    ('37.5', 'Tokens/año'),
    ('Qwen2.5-3B', 'Modelo'),
    ('10.0.50', 'Topología red'),
    ('Figura', 'Figuras'),
    ('Tabla', 'Tablas'),
]
print('Key data points:')
for pattern, desc in checks:
    found = len(re.findall(pattern, content))
    print(f'  {desc} ({pattern}): {found} found')

# Verify no incomplete TikZ environments
tikz_open = len(re.findall(r'\\\\begin\\{tikz\\}', content))
tikz_close = len(re.findall(r'\\\\end\\{tikz\\}', content))
print(f'TikZ environments - open: {tikz_open}, closed: {tikz_close}')

# Verify no incomplete table environments
table_open = len(re.findall(r'\\\\begin\\{table\\}', content))
table_close = len(re.findall(r'\\\\end\\{table\\}', content))
print(f'Table environments - open: {table_open}, closed: {table_close}')

# Word count rough estimate
words = len(content.split())
print(f'Approximate word count: {words}')

print('\\nVerification complete!')
# Representación Numérica en la Computadora

Solución en Python de la Tarea 1 del curso de Métodos Numéricos (Maestría en Ciencias con Especialidad en Computación y Matemáticas Industriales, CIMAT), impartido por el Dr. Luis Daniel Blanco Cocom.

Es la primera tarea del curso — introduce los temas que recorren el resto de la serie: cómo la computadora representa números en punto flotante, y cómo los errores de redondeo y truncamiento se propagan en cálculos numéricos.

## Descripción

Tres ejercicios sobre representación numérica en punto flotante:

- **Sistema de numeración binario a la medida** — diseño teórico de un sistema signo/exponente/mantisa de 12 bits, sin código asociado (desarrollo puramente matemático en el reporte: rango representable, número mínimo y máximo, y un ejemplo de número no representable).
- **Sucesión recurrente** `xₙ₊₁ = 2ⁿ⁻¹ᐟ²√(1-√(1-4¹⁻ⁿxₙ²))` — converge analíticamente a `π`, pero al calcularla recursivamente en la computadora, el error de redondeo se amplifica en cada paso hasta que, alrededor de `n = 50`, los términos dejan de acercarse a `π` y divergen a valores absurdamente grandes.
- **Épsilon de la máquina** — el número representable más pequeño tal que `1 + ε > 1`; se calcula dividiendo `ε` entre 2 repetidamente hasta que la suma con 1 deja de cambiar.

## Contenido

| Archivo | Descripción |
|---|---|
| `src/sucesion.py` | Calcula términos de la sucesión recurrente para los valores de `n` que el usuario indique, y grafica los términos de `n = 2` a `100` para mostrar la divergencia numérica. |
| `src/epsilon_maquina.py` | Calcula el épsilon de la máquina en precisión doble (el tipo `float` de Python). |
| `docs/reporte.pdf` | Reporte completo: desarrollo del sistema de numeración binario (ejercicio 1, sin código), resultados y gráfica de la sucesión, y el épsilon de la máquina. |
| `docs/enunciado.pdf` | Enunciado original de la tarea. |

## Ejecución

Ambos scripts son de Python estándar, sin dependencias más allá de `matplotlib` (para `sucesion.py`):

```bash
pip install matplotlib
python3 src/sucesion.py
python3 src/epsilon_maquina.py
```

**`sucesion.py`** pide por teclado una lista de valores de `n` separados por comas, e imprime el término `xₙ` correspondiente a cada uno; después abre una gráfica de la sucesión completa de `n = 2` a `100`.

```
Ingresa los valores de n: 6,7,8,9,10,12,18,20
[3.136548490545941, 3.140331156954739, 3.141277250932757, 3.1415138011441455, 3.1415729403678827, 3.141591421504635, 3.1415927591577, 3.141594125195191]
```

**`epsilon_maquina.py`** no recibe entrada; imprime cada valor de `epsilon` mientras `1 + epsilon > 1`, deteniéndose cuando dejan de ser distinguibles en precisión doble.

## Resultados principales

- **Sucesión**: para `n = 6` hasta `20`, los términos se acercan cada vez más a `π ≈ 3.14159` — pero para `n = 50` y `n = 100` los valores se disparan a `~4.19×10⁶` y `~4.72×10²¹` respectivamente. Esto ocurre porque, a medida que la diferencia entre términos consecutivos se hace más pequeña que la precisión de punto flotante disponible, la resta interna `1 - √(1 - 4¹⁻ⁿxₙ²)` pierde cifras significativas (cancelación catastrófica), y ese error se amplifica exponencialmente en las iteraciones siguientes.
- **Épsilon de la máquina**: el último valor impreso antes de que `1 + epsilon` deje de ser mayor que `1` es `≈ 2.22×10⁻¹⁶`, consistente con la precisión estándar de un `double` de 64 bits (IEEE 754), que Python usa por defecto para `float`.

Ver `docs/reporte.pdf` para el desarrollo completo del ejercicio 1 (sistema de numeración binario a la medida) y la explicación detallada de la cancelación catastrófica en la sucesión.

## Autor

Kathia Rangel Pompa — Maestría en Ciencias de la Computación, CIMAT

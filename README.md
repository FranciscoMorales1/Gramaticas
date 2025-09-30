
```markdown
# Análisis de Gramáticas – FIRST, FOLLOW y Tabla LL(1)

Este proyecto implementa en Python los algoritmos clásicos para:

- Cálculo de conjuntos **FIRST** (Primeros).  
- Cálculo de conjuntos **FOLLOW** (Siguientes).  
- Construcción de la **tabla de predicción LL(1)**.  
- Detección de **conflictos LL(1)**.  

---

## Gramáticas de ejemplo

### Gramática G1 (Ejercicio 1)
```

S → A uno B C
S → S dos
A → B C D
A → A tres
A → ε
B → D cuatro C tres
B → ε
C → cinco D B
C → ε
D → seis
D → ε

```

### Gramática G2 (Ejercicio 2)
```

S → A B uno
A → dos B
A → ε
B → C D
B → tres
B → ε
C → cuatro A B
C → cinco
D → seis
D → ε

````

---

## Ejecución

Para correr el programa:

```bash
python parser.py
````

El archivo `parser.py` contiene ambas gramáticas y los algoritmos necesarios.

---

## Resultados obtenidos

### Gramática G1

```
FIRST:
  S: {cuatro, tres, cinco, seis, uno}
  A: {cuatro, tres, cinco, seis, ε}
  B: {ε, cuatro, seis}
  C: {ε, cinco}
  D: {ε, seis}

FOLLOW:
  S: {dos, $}
  A: {uno, tres}
  B: {tres, cinco, seis, uno, dos, $}
  C: {uno, tres, dos, $, seis}
  D: {cuatro, tres, seis, uno, dos, $}

Conflicts:
  ('S', 'cuatro'), ('S', 'tres'), ('S', 'cinco'),
  ('S', 'seis'), ('S', 'uno'), ('A', 'cuatro'),
  ('A', 'tres'), ('A', 'cinco'), ('A', 'seis'),
  ('A', 'uno'), ('B', 'seis'), ('D', 'seis')
```

👉 Aquí se observa que `S` y `A` tienen **recursión por la izquierda** y que existen múltiples choques entre `FIRST` y `FOLLOW`. Por ello **la gramática no es LL(1)**.

---

### Gramática G2

```
FIRST:
  S: {uno, cuatro, tres, dos, cinco}
  A: {dos, ε}
  B: {ε, cuatro, tres, cinco}
  C: {cuatro, cinco}
  D: {ε, seis}

FOLLOW:
  S: {$}
  A: {cuatro, tres, cinco, seis, uno}
  B: {cuatro, tres, cinco, seis, uno}
  C: {cuatro, tres, cinco, seis, uno}
  D: {cuatro, tres, cinco, seis, uno}

Conflicts:
  ('B', 'cuatro'), ('B', 'tres')
```

👉 Aunque `S` y `A` no presentan recursión por la izquierda, los `ε` en `A`, `B` y `D` provocan choques `FIRST/FOLLOW`. **La gramática tampoco es LL(1)**.

---

## Conclusiones

* El código implementa correctamente los algoritmos de análisis.
* Ambas gramáticas presentan **conflictos LL(1)**:

  * **G1**: por recursión por la izquierda y múltiples ε-producciones.
  * **G2**: por solapamientos `FIRST/FOLLOW` debidos a ε-producciones.
* En consecuencia, **ninguna de las dos puede ser usada directamente en un parser predictivo descendente LL(1)**.
* Para analizarlas correctamente sería necesario:

  * Eliminar recursión por la izquierda.
  * Factorizar producciones comunes.
  * O bien, utilizar un parser más potente (LL(k) con k>1 o LR(1)).

---

## Objetivo del proyecto

El propósito de este proyecto **no es obtener gramáticas LL(1) válidas**, sino **mostrar paso a paso**:

1. Cómo se calculan los conjuntos **FIRST** y **FOLLOW**.
2. Cómo se construye la **tabla de predicción**.
3. Cómo se detectan los **conflictos** que hacen que una gramática no sea LL(1).

Esto ilustra la importancia de transformar las gramáticas o de elegir otro método de parsing cuando LL(1) no es aplicable.

```

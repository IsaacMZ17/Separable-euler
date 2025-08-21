
# Actividad 2 — Comparar soluciones analíticas y numéricas (Euler)

**EDO separable elegida:**  
\[ \frac{dy}{dt} = t\,y, \quad y(0) = 1 \]

**Solución analítica por separación de variables:**
\[
\frac{1}{y} \, dy = t \, dt
\quad\Rightarrow\quad
\ln|y| = \frac{t^2}{2} + C
\quad\Rightarrow\quad
y(t) = K\,e^{t^2/2}
\]
Con la condición inicial \(y(0) = 1\) se obtiene \(K=1\), luego:
\[ y(t) = e^{t^2/2}. \]

**Aproximación numérica (método de Euler):**
- Intervalo: \( t \in [0, 1] \)
- Paso: \( h = 0.2 \)
- Fórmula de Euler explícito:
  \[ y_{n+1} = y_n + h \, f(t_n, y_n), \qquad f(t,y)=t\,y. \]

## Estructura
- `main.py`: código que calcula la solución con Euler, la exacta y guarda resultados/figuras.
- `resultados.csv`: tabla con \(t\), \(y_{Euler}\), \(y_{exacta}\) y error.
- `comparison_plot.png`: gráfica de comparación.
- `error_plot.png`: gráfica del error absoluto.

## Cómo ejecutar
```bash
# (Opcional) Crear y activar entorno virtual
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS/Linux
source .venv/bin/activate

# Instalar dependencias estándar (matplotlib, pandas, numpy)
pip install -r requirements.txt

# Ejecutar
python main.py
```

Al ejecutar, se imprimirá en consola una tabla con la comparación y se generarán:
- `resultados.csv`
- `comparison_plot.png`
- `error_plot.png`

## Explicación breve del problema
1. Se toma una EDO **separable** \( \frac{dy}{dt} = t\,y \) y se resuelve analíticamente por **separación de variables** para obtener la **solución exacta** \( y(t) = e^{t^2/2} \).
2. Se implementa el **método de Euler** con \( h=0.2 \) en \( [0,1] \) para aproximar la solución numéricamente.
3. Se comparan valores exactos vs aproximados, y se grafica el **error absoluto**.

## Cómo subirlo a GitHub (paso a paso)
> Reemplaza `TU_USUARIO` y el nombre de repo por los tuyos.

1. Crea un repositorio vacío en GitHub (sin README ni .gitignore para evitar conflictos), por ejemplo: `actividad2-separable-euler`.
2. En tu máquina, dentro de la carpeta del proyecto:
   ```bash
   git init
   git add .
   git commit -m "Actividad 2: solución analítica y Euler (h=0.2)"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/actividad2-separable-euler.git
   git push -u origin main
   ```

Si tu repositorio remoto **ya** tiene commits (por ejemplo, creaste el README en GitHub),
primero trae esos cambios y resuelve posibles conflictos:
```bash
git pull --rebase origin main
git push -u origin main
```

---
_Hecho con Python, NumPy, Pandas y Matplotlib._

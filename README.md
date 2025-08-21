# Actividad 2 — Comparar soluciones analíticas y numéricas (Euler)

**EDO separable elegida:**  
dy/dt = t * y ,   y(0) = 1

**Solución analítica por separación de variables:**

1. Separa variables:  
   (1/y) dy = t dt  

2. Integra ambos lados:  
   ln|y| = (t^2)/2 + C  

3. Reescribe:  
   y(t) = K * e^(t^2/2)  

4. Aplica condición inicial:  
   y(0) = 1 → K = 1  

**Solución exacta:**  
y(t) = e^(t^2/2)

---

**Aproximación numérica (método de Euler):**
- Intervalo: t en [0, 1]  
- Paso: h = 0.2  
- Fórmula de Euler explícito:  

  y(n+1) = y(n) + h * f(t(n), y(n)),   con f(t,y) = t * y

---

## Estructura
- `main.py`: código que calcula la solución con Euler, la exacta y guarda resultados/figuras.  
- `resultados.csv`: tabla con t, y_Euler, y_exacta y error.  
- `comparison_plot.png`: gráfica de comparación.  
- `error_plot.png`: gráfica del error absoluto.  

---

## Cómo ejecutar
```bash
# (Opcional) Crear y activar entorno virtual
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Instalar dependencias estándar (matplotlib, pandas, numpy)
pip install -r requirements.txt

# Ejecutar
python main.py
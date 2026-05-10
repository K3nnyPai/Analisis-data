## Requisitos previos

Antes de correr el código necesitas tener instalado:

- **Python 3.8 o superior** → [Descargar aquí](https://www.python.org/downloads/)
- **pip** (viene incluido con Python)

---

## Pasos para ejecutar el código

### 1. Clonar el repositorio

Abre una terminal (o símbolo del sistema) y ejecuta:

```bash
git clone https://github.com/K3nnyPai/Analisis-data.git
cd Analisis-data
```

### 2. Instalar las librerías necesarias

```bash
pip install pandas numpy matplotlib
```

> Si usas **Anaconda**, estas librerías ya vienen instaladas por defecto.

### 3. Agregar los archivos de datos

Coloca los siguientes archivos CSV en la **misma carpeta** que el script:

- `solicitud_creditos_info.csv`
- `Employees.csv`

### 4. Ejecutar el análisis

```bash
python analisis_tucreditoco.py
```

Al finalizar verás en la terminal los resultados del análisis y se generará automáticamente el archivo `tucreditoco_eda.png` con todos los gráficos.

---

## ¿Qué hace el código?

El script realiza las siguientes etapas en orden:

| Etapa | Descripción |
|-------|-------------|
| **1. Carga de datos** | Lee los dos CSV y muestra dimensiones y tipos de variables |
| **2. Limpieza** | Convierte edad y antigüedad laboral de días a años |
| **3. Variable derivada** | Calcula el ratio `préstamo / ingreso anual` |
| **4. Estadísticas descriptivas** | Tasa de mora global, ingresos, montos, ratios |
| **5. Segmentación** | Mora por oficina, tipo de ingreso, género y grupo de ratio |
| **6. Análisis de empleados** | Cruza créditos con perfil del empleado (educación, score) |
| **7. Visualizaciones** | Genera 6 gráficos y los guarda como PNG |

---

## Librerías utilizadas

| Librería | Versión mínima | Uso |
|----------|---------------|-----|
| `pandas` | 1.3+ | Manipulación y análisis de datos |
| `numpy` | 1.21+ | Cálculos numéricos |
| `matplotlib` | 3.4+ | Visualizaciones y gráficos |

---

## Ejemplo de salida

Al ejecutar el script se genera un panel de 6 gráficos que incluye:

- Tasa de mora por oficina
- Mora por tipo de ingreso del cliente
- Mora por género
- Distribución del ratio crédito/ingreso
- Score crediticio vs estado de mora
- Tasa de mora por grupo de ratio

---

## Autor

Desarrollado como entregable académico para el módulo de **Ciencia de datos para la toma de decisiones estratégicas**.
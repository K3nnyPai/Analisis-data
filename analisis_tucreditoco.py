# =============================================================
# ANÁLISIS EXPLORATORIO DE DATOS – TuCréditoCo
# Curso: Ciencia de datos para la toma de decisiones estratégicas
# =============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ──────────────────────────────────────────────
# 1. CARGA Y REVISIÓN INICIAL DE LOS DATOS
# ──────────────────────────────────────────────
df  = pd.read_csv("solicitud_creditos_info.csv")
emp = pd.read_csv("Employees.csv")

print("=== DIMENSIONES ===")
print(f"Créditos:  {df.shape[0]:,} filas × {df.shape[1]} columnas")
print(f"Empleados: {emp.shape[0]} filas × {emp.shape[1]} columnas")

print("\n=== TIPOS DE VARIABLES ===")
print(df.dtypes)

print("\n=== VALORES NULOS ===")
nulls = df.isnull().sum()
print(nulls[nulls > 0] if nulls.any() else "Sin valores nulos")

# Conversión de edad a años (viene en días negativos)
df["age_years"]      = abs(df["age"])      / 365
df["work_age_years"] = abs(df["work_age"]) / 365

# Variable derivada: ratio préstamo / ingreso
df["ratio_loan_income"] = df["loan_amount"] / df["total_income"]

# ──────────────────────────────────────────────
# 2. ESTADÍSTICAS DESCRIPTIVAS CLAVE
# ──────────────────────────────────────────────
print("\n=== TASA GLOBAL DE MORA ===")
print(f"  {df['default'].mean():.2%}  ({df['default'].sum():,} créditos en mora de {len(df):,})")

print("\n=== INGRESO Y MONTO PROMEDIO ===")
print(f"  Ingreso anual promedio : €{df['total_income'].mean():,.0f}")
print(f"  Monto crédito promedio : €{df['loan_amount'].mean():,.0f}")
print(f"  Ratio promedio         : {df['ratio_loan_income'].mean():.2f}x")

print("\n=== CRÉDITOS CON RATIO > 10 (alto riesgo) ===")
alto_riesgo = df[df["ratio_loan_income"] > 10]
print(f"  Total        : {len(alto_riesgo):,} ({len(alto_riesgo)/len(df):.1%} del total)")
print(f"  Tasa de mora : {alto_riesgo['default'].mean():.2%}")
print(f"  Tasa de mora (ratio ≤ 10): {df[df['ratio_loan_income']<=10]['default'].mean():.2%}")

# ──────────────────────────────────────────────
# 3. MORA POR SEGMENTOS
# ──────────────────────────────────────────────
print("\n=== MORA POR OFICINA ===")
office = df.groupby("Office").agg(
    n_creditos=("default", "count"),
    tasa_mora=("default", "mean"),
    loan_promedio=("loan_amount", "mean"),
    income_promedio=("total_income", "mean"),
).round(3)
office["ratio"] = (office["loan_promedio"] / office["income_promedio"]).round(2)
print(office.sort_values("tasa_mora", ascending=False).to_string())

print("\n=== MORA POR TIPO DE INGRESO ===")
print(df.groupby("income_type")["default"]
      .agg(["count","mean"]).sort_values("mean", ascending=False).round(3).to_string())

print("\n=== MORA POR GÉNERO ===")
print(df.groupby("gender")["default"]
      .agg(["count","mean"]).round(3).to_string())

print("\n=== MORA POR GRUPOS DE RATIO ===")
bins   = [0, 2, 5, 10, 100]
labels = ["0-2x", "2-5x", "5-10x", ">10x"]
df["ratio_group"] = pd.cut(df["ratio_loan_income"], bins=bins, labels=labels)
print(df.groupby("ratio_group", observed=True)["default"]
      .agg(["count","mean"]).round(3).to_string())

print("\n=== SCORE CREDITICIO vs MORA ===")
print(df.groupby("default")[["external_score_1","external_score_2"]]
      .mean().round(3).to_string())

# ──────────────────────────────────────────────
# 4. ANÁLISIS DE EMPLEADOS
# ──────────────────────────────────────────────
merged = df.merge(emp, on="Employee", how="left")

print("\n=== MORA POR NIVEL EDUCATIVO DEL EMPLEADO ===")
print(merged.groupby("employee_estudios")["default"]
      .agg(["count","mean"]).sort_values("mean", ascending=False).round(3).to_string())

emp_stats = df.groupby("Employee").agg(
    n_creditos=("default", "count"),
    tasa_mora=("default", "mean"),
).round(3)
print("\n=== TOP 10 EMPLEADOS CON MAYOR MORA (mín. 5 créditos) ===")
print(emp_stats[emp_stats["n_creditos"] >= 5]
      .sort_values("tasa_mora", ascending=False).head(10).to_string())

# ──────────────────────────────────────────────
# 5. VISUALIZACIONES
# ──────────────────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle("TuCréditoCo – Análisis Exploratorio de Datos",
             fontsize=16, fontweight="bold")

media_global = df["default"].mean()

# 5.1 Mora por oficina
ax = axes[0, 0]
office_mora = df.groupby("Office")["default"].mean().sort_values(ascending=False)
ax.bar(range(len(office_mora)),
       office_mora.values,
       color=["#e74c3c" if v > 0.105 else "#3498db" for v in office_mora.values])
ax.axhline(media_global, color="black", linestyle="--",
           label=f"Media global ({media_global:.1%})")
ax.set_title("Tasa de mora por oficina", fontweight="bold")
ax.set_xlabel("Oficinas (ordenadas)"); ax.set_ylabel("Tasa de mora")
ax.set_xticks([])
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))
ax.legend()

# 5.2 Mora por tipo de ingreso
ax = axes[0, 1]
inc = df.groupby("income_type")["default"].mean().sort_values(ascending=False)
ax.barh(inc.index, inc.values,
        color=["#e74c3c" if v > media_global else "#3498db" for v in inc.values])
ax.axvline(media_global, color="black", linestyle="--", label="Media global")
ax.set_title("Tasa de mora por tipo de ingreso", fontweight="bold")
ax.set_xlabel("Tasa de mora")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))
ax.legend()

# 5.3 Mora por género
ax = axes[0, 2]
gm = df.groupby("gender")["default"].mean()
gc = df.groupby("gender")["default"].count()
ax.bar([f"{g}\n(n={gc[g]:,})" for g in gm.index], gm.values,
       color=["#9b59b6", "#e67e22"])
ax.axhline(media_global, color="black", linestyle="--", label="Media global")
ax.set_title("Tasa de mora por género", fontweight="bold")
ax.set_ylabel("Tasa de mora")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.1%}"))
ax.legend()

# 5.4 Distribución ratio préstamo/ingreso
ax = axes[1, 0]
rc = df["ratio_loan_income"].clip(0, 20)
ax.hist(rc[df["default"]==0], bins=50, alpha=0.6, label="Sin mora",
        color="#2ecc71", density=True)
ax.hist(rc[df["default"]==1], bins=50, alpha=0.6, label="En mora",
        color="#e74c3c", density=True)
ax.axvline(10, color="black", linestyle="--", label="Umbral ratio = 10")
ax.set_title("Distribución ratio crédito/ingreso", fontweight="bold")
ax.set_xlabel("Ratio préstamo / ingreso anual"); ax.set_ylabel("Densidad")
ax.legend()

# 5.5 Score crediticio vs mora
ax = axes[1, 1]
ms  = df[df["default"]==1][["external_score_1","external_score_2"]].mean()
nms = df[df["default"]==0][["external_score_1","external_score_2"]].mean()
x = np.arange(2); w = 0.35
ax.bar(x - w/2, [ms["external_score_1"],  ms["external_score_2"]],  w,
       label="En mora",   color="#e74c3c")
ax.bar(x + w/2, [nms["external_score_1"], nms["external_score_2"]], w,
       label="Sin mora",  color="#2ecc71")
ax.set_title("Score crediticio promedio\npor estado de mora", fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels(["Score externo 1", "Score externo 2"])
ax.set_ylabel("Score promedio (normalizado)"); ax.legend()

# 5.6 Mora por grupo de ratio
ax = axes[1, 2]
rg = df.groupby("ratio_group", observed=True)["default"].agg(["mean","count"])
bars = ax.bar(rg.index, rg["mean"],
              color=["#2ecc71","#f39c12","#e67e22","#e74c3c"])
for bar, (idx, row) in zip(bars, rg.iterrows()):
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 0.003,
            f"{row['mean']:.1%}\n(n={int(row['count']):,})",
            ha="center", va="bottom", fontsize=8)
ax.set_title("Tasa de mora por grupo\nratio crédito/ingreso", fontweight="bold")
ax.set_xlabel("Ratio crédito / ingreso anual"); ax.set_ylabel("Tasa de mora")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))

plt.tight_layout()
plt.savefig("tucreditoco_eda.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nAnálisis completado. Gráfico guardado como tucreditoco_eda.png")

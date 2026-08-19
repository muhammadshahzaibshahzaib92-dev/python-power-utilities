import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------
# CSV FILE READ KARNA
# (ETAP se export ki hui load flow results file)
# ---------------------------------------------
df = pd.read_csv("sample_loadflow_data.csv")

print(df.columns)
print(df.head())


# ---------------------------------------------
# EK HI PAGE PAR DONO CHARTS (1 row, 2 columns)
# ---------------------------------------------
plt.figure(figsize=(12, 5))   # Pura page ka size (chaura aur lamba)

# ---- Bayan Taraf: LINE CHART ----
plt.subplot(1, 2, 1)   # (1 row, 2 columns, 1st chart)
plt.plot(df["Bus_ID"], df["Voltage_Mag_pct"], marker="o", color="#0B2545", linewidth=2)
plt.title("Voltage % per Bus")
plt.xlabel("Bus")
plt.ylabel("Voltage (%)")
plt.grid(alpha=0.3)

# ---- Dayan Taraf: PIE CHART ----
plt.subplot(1, 2, 2)   # (1 row, 2 columns, 2nd chart)
colors = ["#0B2545", "#C9A227", "#1B3A6B", "#E8D48A", "#4C6491"]
plt.pie(df["Load_MW"], labels=df["Bus_ID"], autopct="%1.1f%%", colors=colors)
plt.title("Load Distribution per Bus")

# ---------------------------------------------
# Poora page save aur dikhana
# ---------------------------------------------
plt.tight_layout()   # Dono charts ke beech sahi spacing
plt.savefig("results/combined_chart.png", dpi=200)
print("\nChart saved: results/combined_chart.png")

"""Generate publication-style figures for the Ghazipur health burden manuscript."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 150,
    "savefig.dpi": 320,
})

NAVY = "#1f3a5f"
TEAL = "#2a9d8f"
ORANGE = "#e76f51"
GOLD = "#d99a1e"
PURPLE = "#6a4c93"
GRAY = "#6b7280"
RED = "#b23a48"


def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 1
fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.5))
rounds = ["NFHS-3\n2005-06\n(UP state)", "NFHS-4\n2015-16", "NFHS-5\n2019-21", "NFHS-6\n2023-24"]
x = np.arange(4)

ax = axes[0]
series_a = {
    "Institutional births": ([20.6, 75.3, 88.3, 89.1], NAVY, "o", "-"),
    "Full immunisation (12-23 mo.)": ([23.0, 40.2, 60.8, 70.0], TEAL, "s", "-"),
}
offs_a = {
    "Institutional births": [(0, 9), (0, 9), (0, 9), (0, 9)],
    "Full immunisation (12-23 mo.)": [(0, 9), (0, 9), (0, 9), (0, 9)],
}
for label, (vals, col, mk, ls) in series_a.items():
    ax.plot(x, vals, marker=mk, color=col, lw=2.0, ms=6, ls=ls, label=label)
    for xi, v, off in zip(x, vals, offs_a[label]):
        if xi == 0:
            if label == "Institutional births":
                ax.annotate(f"{v:.1f}", (xi, v), textcoords="offset points", xytext=(-30, 17),
                            ha="right", va="center", fontsize=8.5, color=col)
            else:
                ax.annotate(f"{v:.1f}", (xi, v), textcoords="offset points", xytext=(-30, -20),
                            ha="right", va="center", fontsize=8.5, color=col)
        else:
            ax.annotate(f"{v:.1f}", (xi, v), textcoords="offset points", xytext=off,
                        ha="center", fontsize=8.5, color=col)
ax.set_xticks(x)
ax.set_xticklabels(rounds)
ax.set_xlim(-0.22, 3.05)
ax.set_ylim(0, 100)
ax.set_ylabel("Percentage (%)")
ax.set_title("A. Maternal and child health")
ax.grid(axis="y", alpha=0.25)
ax.legend(loc="upper left", frameon=False, fontsize=8.4)

ax = axes[1]
series_b = {
    "Any contraceptive method": ([43.6, 35.6, 62.9, 62.1], GRAY, "D", "--"),
    "Any modern method": ([29.3, 27.8, 51.2, 37.3], ORANGE, "^", "-"),
}
for label, (vals, col, mk, ls) in series_b.items():
    ax.plot(x, vals, marker=mk, color=col, lw=2.0, ms=6, ls=ls, label=label)
    for xi, v in zip(x, vals):
        ax.annotate(f"{v:.1f}", (xi, v), textcoords="offset points", xytext=(0, 9),
                    ha="center", fontsize=8.5, color=col)
ax.set_xticks(x)
ax.set_xticklabels(rounds)
ax.set_ylim(0, 100)
ax.set_ylabel("Currently married women (%)")
ax.set_title("B. Family planning")
ax.grid(axis="y", alpha=0.25)
ax.legend(loc="upper left", frameon=False, fontsize=8.4)

fig.suptitle("Maternal and child health service coverage, NFHS-3 to NFHS-6", fontsize=13, fontweight="bold", y=1.02)
fig.text(0.5, -0.04, "NFHS-3 values are Uttar Pradesh state estimates (district estimates were not available); NFHS-4 to NFHS-6 values are Ghazipur district estimates.",
         ha="center", fontsize=7.8, color="#444444")
fig.tight_layout()
save(fig, "fig1_service_coverage_trends")

# ---------------------------------------------------------------- Figure 2
fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
ax = axes[0]
labels = ["NFHS-4\n2015-16", "NFHS-5\n2019-21", "NFHS-6\n2023-24"]
xx = np.arange(3)
w = 0.26
stunt = [41.4, 39.3, 22.7]
waste = [17.7, 25.7, 9.7]
under = [31.7, 38.3, 18.9]
b1 = ax.bar(xx - w, stunt, w, color=NAVY, label="Stunted")
b2 = ax.bar(xx, waste, w, color=ORANGE, label="Wasted")
b3 = ax.bar(xx + w, under, w, color=TEAL, label="Underweight")
for bars in (b1, b2, b3):
    for b in bars:
        ax.annotate(f"{b.get_height():.1f}", (b.get_x() + b.get_width() / 2, b.get_height()),
                    textcoords="offset points", xytext=(0, 3), ha="center", fontsize=7.8)
ax.set_xticks(xx)
ax.set_xticklabels(labels)
ax.set_ylim(0, 50)
ax.set_ylabel("Children under 5 (%)")
ax.set_title("A. Child undernutrition")
ax.legend(frameon=False, fontsize=8, ncol=3, loc="upper right")
ax.grid(axis="y", alpha=0.2)

ax = axes[1]
labels2 = ["NFHS-4\n2015-16", "NFHS-5\n2019-21"]
xx2 = np.arange(2)
w2 = 0.32
child = [68.6, 71.6]
women = [61.9, 45.7]
b1 = ax.bar(xx2 - w2 / 1.9, child, w2, color=NAVY, label="Children 6-59 mo.")
b2 = ax.bar(xx2 + w2 / 1.9, women, w2, color=ORANGE, label="Women 15-49 yr")
for bars in (b1, b2):
    for b in bars:
        ax.annotate(f"{b.get_height():.1f}", (b.get_x() + b.get_width() / 2, b.get_height()),
                    textcoords="offset points", xytext=(0, 3), ha="center", fontsize=8.2)
ax.text(0.98, 0.62, "NFHS-6 did not\nreport anaemia", transform=ax.transAxes, fontsize=8.2,
        color=RED, ha="right", va="center",
        bbox=dict(boxstyle="round,pad=0.35", fc="#fff5f3", ec="#e7b7ae", lw=0.7))
ax.set_xticks(xx2)
ax.set_xticklabels(labels2)
ax.set_ylim(0, 100)
ax.set_ylabel("Anaemic (%)")
ax.set_title("B. Anaemia")
ax.legend(frameon=False, fontsize=8, loc="upper right")
ax.grid(axis="y", alpha=0.2)
fig.suptitle("Child undernutrition and anaemia in Ghazipur district", fontsize=13, fontweight="bold", y=1.02)
fig.tight_layout()
save(fig, "fig2_nutrition_anaemia")

# ---------------------------------------------------------------- Figure 3
fig, ax = plt.subplots(figsize=(8.6, 5.2))
items = [
    ("High/very high blood sugar, women", 8.7, 15.2),
    ("High/very high blood sugar, men", 13.3, 18.5),
    ("Elevated blood pressure, women", 14.2, 18.1),
    ("Elevated blood pressure, men", 20.3, 27.1),
    ("Overweight/obesity, women", 14.3, 25.4),
    ("Any tobacco use, women", 4.4, 7.8),
    ("Any tobacco use, men", 37.7, 40.1),
]
y = np.arange(len(items))[::-1]
for yi, (lab, v5, v6) in zip(y, items):
    ax.plot([v5, v6], [yi, yi], color="#c7c7c7", lw=3.5, zorder=1)
    ax.scatter(v5, yi, s=70, color=GRAY, zorder=3)
    ax.scatter(v6, yi, s=70, color=ORANGE, zorder=3)
    ax.annotate(f"{v5:.1f}", (v5, yi), xytext=(0, -16), textcoords="offset points", ha="center", fontsize=8.3, color="#3a3a3a")
    ax.annotate(f"{v6:.1f}", (v6, yi), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=8.6, color=ORANGE, fontweight="bold")
ax.set_yticks(y)
ax.set_yticklabels([i[0] for i in items], fontsize=9.4)
ax.set_ylim(-0.85, 6.6)
ax.set_xlim(0, 45)
ax.set_xlabel("Prevalence (%)")
ax.set_title("Adult cardiometabolic and behavioural risk factors, NFHS-5 vs NFHS-6", pad=26)
ax.grid(axis="x", alpha=0.22)
ax.scatter([], [], s=70, color=GRAY, label="NFHS-5 (adults 15+)")
ax.scatter([], [], s=70, color=ORANGE, label="NFHS-6 (adults 15+)")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2, frameon=False, fontsize=8.1)
fig.text(0.5, -0.035, "Blood sugar is random capillary glucose (high or very high, or on treatment); blood pressure is elevated (>=140/90 mm Hg, or on treatment).\nBoth rounds measured biomarkers in adults aged 15 years and over.",
         ha="center", fontsize=7.6, color="#444444")
save(fig, "fig3_ncd_risk_factors")

# ---------------------------------------------------------------- Figure 4
years = list(range(2000, 2025))
cases = [2, 2, 3, 2, 2, 0, 9, 8, 18, 29, 8, 36, 80, 64, 51, 112, 79, 68, 27, 14, 2, 1, 0, 1, 1]
fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.0), gridspec_kw={"width_ratios": [2.5, 1]})
ax = axes[0]
colors = [NAVY if y <= 2020 else (ORANGE if y <= 2023 else TEAL) for y in years]
bars = ax.bar(years, cases, color=colors, width=0.72)
for y, c in zip(years, cases):
    if y >= 2020:
        ax.annotate(str(c), (y, c), textcoords="offset points", xytext=(0, 3), ha="center", fontsize=8.2)
ax.annotate("Peak: 112 cases (2015)", xy=(2015, 112), xytext=(2007.8, 100),
            arrowprops=dict(arrowstyle="->", color="#555555"), fontsize=8.6)
ax.set_xticks(range(2000, 2025, 2))
ax.set_xticklabels([str(y) for y in range(2000, 2025, 2)], rotation=45, ha="right")
ax.set_ylabel("Reported malaria cases")
ax.set_title("A. Annual reported malaria cases, 2000-2024")
ax.set_ylim(0, 125)
ax.grid(axis="y", alpha=0.2)
ax.annotate("2024 bar: full-year annual report (1 case);\ndistrict series to April 2024 showed 0\n2021-2024 bars highlighted",
            xy=(0.02, 0.97), xycoords="axes fraction", va="top", fontsize=7.2, color="#444444")

ax = axes[1]
yrs = [2021, 2022, 2023, 2024]
aber = [0.76, 2.16, 4.62, 6.77]
bars = ax.bar(yrs, aber, color=TEAL, width=0.6)
for yr, v in zip(yrs, aber):
    ax.annotate(f"{v:.2f}", (yr, v), textcoords="offset points", xytext=(0, 3), ha="center", fontsize=8.4)
ax.set_ylim(0, 8.2)
ax.set_xticks(yrs)
ax.set_ylabel("ABER (%)")
ax.set_title("B. Annual blood examination rate")
ax.grid(axis="y", alpha=0.2)
fig.suptitle("Malaria in Ghazipur district: reported cases and surveillance intensity", fontsize=13, fontweight="bold", y=1.03)
fig.tight_layout()
save(fig, "fig4_malaria_trends")

# ---------------------------------------------------------------- Figure 5
fig, ax = plt.subplots(figsize=(7.4, 4.4))
labels = ["2021-22\n(NHM PIP / PRC)", "2022\n(Ni-kshay)", "2023\n(Ni-kshay)", "2024\n(Ni-kshay)"]
vals = [3341, 4099, 4867, 6160]
colors = ["#8fb3c9", NAVY, NAVY, NAVY]
bars = ax.bar(range(4), vals, color=colors, width=0.62)
for i, (v, lab) in enumerate(zip(vals, ["~78", "94", "113", "143"])):
    ax.annotate(f"{v:,}\n({lab}/100,000)", (i, v), textcoords="offset points", xytext=(0, 5),
                ha="center", fontsize=8.8)
ax.set_xticks(range(4))
ax.set_xticklabels(labels, fontsize=9)
ax.set_ylim(0, 7800)
ax.set_ylabel("TB patients notified")
ax.set_title("Tuberculosis notifications in Ghazipur district, 2021-2024")
ax.grid(axis="y", alpha=0.2)
ax.annotate("Rates use projected district population (4.30-4.38 million).\n2021-22 is a financial-year NHM reporting figure; 2022-2024 are calendar-year Ni-kshay notifications.",
            xy=(0.01, 0.97), xycoords="axes fraction", va="top", fontsize=7.6, color="#444444")
save(fig, "fig5_tb_notifications")

# ---------------------------------------------------------------- Figure 6
fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.8), gridspec_kw={"width_ratios": [1.25, 1]})
ax = axes[0]
roles = [
    ("Radiologist", 100.0),
    ("Obstetrician/gynaecologist", 92.9),
    ("Anaesthetist", 78.6),
    ("Surgeon", 78.6),
    ("ANM", 41.6),
    ("CHO/MLHP", 41.3),
    ("Pharmacist", 33.1),
    ("Staff nurse", 32.0),
    ("Medical officer (MBBS)", 26.9),
]
ypos = np.arange(len(roles))[::-1]
vals = [r[1] for r in roles]
cols = [RED if v >= 70 else (ORANGE if v >= 35 else GOLD) for v in vals]
ax.barh(ypos, vals, color=cols, height=0.68)
for yp, v in zip(ypos, vals):
    ax.annotate(f"{v:.1f}%", (v, yp), xytext=(4, 0), textcoords="offset points", va="center", fontsize=8.4)
ax.set_yticks(ypos)
ax.set_yticklabels([r[0] for r in roles], fontsize=8.8)
ax.set_xlim(0, 112)
ax.set_xlabel("Vacant sanctioned posts (%)")
ax.set_title("A. Human-resource vacancies")
ax.grid(axis="x", alpha=0.2)

ax = axes[1]
stages = ["CBAC forms\ncompleted", "Hypertension\nscreened", "Diabetes\nscreened", "Oral cancer\nscreened"]
counts = [51195, 48095, 48093, 48081]
bars = ax.bar(range(4), counts, color=[GRAY, NAVY, TEAL, PURPLE], width=0.66)
for i, v in enumerate(counts):
    ax.annotate(f"{v:,}", (i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
ax.set_xticks(range(4))
ax.set_xticklabels(stages, fontsize=8.2)
ax.set_ylim(0, 60000)
ax.set_ylabel("People (n)")
ax.set_title("B. NCD screening, 2021-22")
ax.grid(axis="y", alpha=0.2)
ax.text(0.98, 0.95, "Breast and cervical\ncancer screening: not done", transform=ax.transAxes,
        ha="right", va="top", fontsize=8.2, color=RED,
        bbox=dict(boxstyle="round,pad=0.35", fc="#fff5f3", ec="#e7b7ae", lw=0.7))
fig.suptitle("Public-sector health-system readiness in Ghazipur district, 2021-22", fontsize=13, fontweight="bold", y=1.02)
fig.text(0.5, -0.045, "Source: PRC-IEG monitoring report of the NHM Programme Implementation Plan, field visit November 2022 (data for 2021-22).\nScreening counts are cumulative public-sector reports from 132 sub-centre HWCs, 38 PHC-HWCs and 1 UPHC-HWC.",
         ha="center", fontsize=7.6, color="#444444")
fig.tight_layout()
save(fig, "fig6_health_system_readiness")


# ---------------------------------------------------------------- Figure 4 composite (main)
fig = plt.figure(figsize=(9.8, 8.2))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.0], hspace=0.52, wspace=0.27)
ax = fig.add_subplot(gs[0, 0])
colors = [NAVY if y <= 2020 else (ORANGE if y <= 2023 else TEAL) for y in years]
bars = ax.bar(years, cases, color=colors, width=0.72)
for y, c in zip(years, cases):
    if y >= 2020:
        ax.annotate(str(c), (y, c), textcoords="offset points", xytext=(0, 3), ha="center", fontsize=8.2)
ax.annotate("Peak: 112 cases (2015)", xy=(2015, 112), xytext=(2003.5, 102),
            arrowprops=dict(arrowstyle="->", color="#555555"), fontsize=8.0)
ax.set_xticks(range(2000, 2025, 2))
ax.set_xticklabels([str(y) for y in range(2000, 2025, 2)], rotation=45, ha="right", fontsize=8.4)
ax.set_ylabel("Reported cases")
ax.set_title("A. Malaria cases, 2000-2024")
ax.set_ylim(0, 128)
ax.grid(axis="y", alpha=0.2)
ax.annotate("2024 bar: full-year annual report (1 case);\ndistrict series to April 2024 showed 0\n2021-2024 bars highlighted",
            xy=(0.02, 0.97), xycoords="axes fraction", va="top", fontsize=7.0, color="#444444")

ax = fig.add_subplot(gs[0, 1])
yrs = [2021, 2022, 2023, 2024]
aber = [0.76, 2.16, 4.62, 6.77]
bars = ax.bar(yrs, aber, color=TEAL, width=0.6)
for yr, v in zip(yrs, aber):
    ax.annotate(f"{v:.2f}", (yr, v), textcoords="offset points", xytext=(0, 3), ha="center", fontsize=8.4)
ax.set_ylim(0, 8.2)
ax.set_xticks(yrs)
ax.set_ylabel("ABER (%)")
ax.set_title("B. Annual blood examination rate")
ax.grid(axis="y", alpha=0.2)

ax = fig.add_subplot(gs[1, :])
labels = ["2021-22\n(NHM PIP / PRC)", "2022\n(Ni-kshay)", "2023\n(Ni-kshay)", "2024\n(Ni-kshay)"]
vals = [3341, 4099, 4867, 6160]
colors2 = ["#8fb3c9", NAVY, NAVY, NAVY]
bars = ax.bar(range(4), vals, color=colors2, width=0.56)
for i, (v, lab) in enumerate(zip(vals, ["~78", "94", "113", "143"])):
    ax.annotate(f"{v:,}  ({lab}/100,000)", (i, v), textcoords="offset points", xytext=(0, 5),
                ha="center", fontsize=9.0)
ax.set_xticks(range(4))
ax.set_xticklabels(labels, fontsize=9.0)
ax.set_ylim(0, 7600)
ax.set_ylabel("TB patients notified")
ax.set_title("C. Tuberculosis notifications, 2021-2024")
ax.grid(axis="y", alpha=0.2)
ax.annotate("Rates use projected district population (4.30-4.38 million). 2021-22 is a financial-year NHM reporting figure;\n2022-2024 are calendar-year Ni-kshay notifications and are not strictly comparable with 2021-22.",
            xy=(0.01, 0.97), xycoords="axes fraction", va="top", fontsize=7.4, color="#444444")
fig.suptitle("Malaria and tuberculosis in Ghazipur district", fontsize=13.5, fontweight="bold", y=0.98)
save(fig, "fig4_malaria_tb_composite")

print("Figures written to", OUT)

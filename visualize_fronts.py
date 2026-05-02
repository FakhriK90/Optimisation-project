#!/usr/bin/env python3
"""
Visualize NSGA-II Pareto fronts for WFG problems
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import os
import glob

# Récupérer tous les fichiers FUN trouvés
fun_files_2d = sorted(glob.glob("FUN_WFG*_2obj_run*.tsv"))
fun_files_3d = sorted(glob.glob("FUN_WFG*_3obj_run*.tsv"))

ref_files_2d = sorted(glob.glob("referenceFronts/WFG.2D/*.pf"))
ref_files_3d = sorted(glob.glob("referenceFronts/WFG.3D/*.pf"))

print(f"Fichiers FUN 2D trouvés: {len(fun_files_2d)}")
print(f"Fichiers FUN 3D trouvés: {len(fun_files_3d)}")

def load_front(filename):
    """Charger un front depuis un fichier"""
    try:
        data = np.loadtxt(filename)
        if data.ndim == 1:
            data = data.reshape(1, -1)
        return data
    except:
        return None

# ────── VISUALISATIONS 2D ──────

fig, axes = plt.subplots(3, 3, figsize=(15, 12))
fig.suptitle("NSGA-II WFG Problems (2 Objectives) - Pareto Fronts", fontsize=16, fontweight='bold')

for idx, problem in enumerate(["WFG1", "WFG2", "WFG3", "WFG4", "WFG5", "WFG6", "WFG7", "WFG8", "WFG9"]):
    ax = axes[idx // 3, idx % 3]
    
    # Charger le front de référence
    ref_file = f"referenceFronts/WFG.2D/{problem}.2D.pf"
    ref_front = load_front(ref_file)
    
    # Charger et afficher les fronts trouvés (dernière exécution)
    fun_files = [f for f in fun_files_2d if problem in f]
    if fun_files:
        found_front = load_front(fun_files[-1])  # Dernier run
        if found_front is not None:
            ax.scatter(found_front[:, 0], found_front[:, 1], c='red', s=50, alpha=0.6, label='NSGA-II')
    
    # Afficher le front de référence
    if ref_front is not None:
        ax.plot(ref_front[:, 0], ref_front[:, 1], 'b-', alpha=0.3, linewidth=1, label='Reference')
        ax.scatter(ref_front[:, 0], ref_front[:, 1], c='blue', s=20, alpha=0.3)
    
    ax.set_title(f"{problem} (2 objectifs)", fontweight='bold')
    ax.set_xlabel("f1")
    ax.set_ylabel("f2")
    ax.grid(True, alpha=0.3)
    if idx == 0:
        ax.legend(loc='best', fontsize=8)

plt.tight_layout()
plt.savefig("NSGAII_WFG_2D_Fronts.png", dpi=300, bbox_inches='tight')
print("✅ Sauvegardé: NSGAII_WFG_2D_Fronts.png")
plt.close()

# ────── VISUALISATIONS 3D ──────

fig = plt.figure(figsize=(18, 12))
fig.suptitle("NSGA-II WFG Problems (3 Objectives) - Pareto Fronts", fontsize=16, fontweight='bold')

for idx, problem in enumerate(["WFG1", "WFG2", "WFG3", "WFG4", "WFG5", "WFG6", "WFG7", "WFG8", "WFG9"]):
    ax = fig.add_subplot(3, 3, idx + 1, projection='3d')
    
    # Charger le front de référence
    ref_file = f"referenceFronts/WFG.3D/{problem}.3D.pf"
    ref_front = load_front(ref_file)
    
    # Charger et afficher les fronts trouvés (dernière exécution)
    fun_files = [f for f in fun_files_3d if problem in f]
    if fun_files:
        found_front = load_front(fun_files[-1])  # Dernier run
        if found_front is not None:
            ax.scatter(found_front[:, 0], found_front[:, 1], found_front[:, 2], 
                      c='red', s=30, alpha=0.6)
    
    # Afficher le front de référence
    if ref_front is not None:
        ax.scatter(ref_front[:, 0], ref_front[:, 1], ref_front[:, 2], 
                  c='blue', s=10, alpha=0.3)
    
    ax.set_title(f"{problem} (3D)", fontweight='bold', fontsize=10)
    ax.set_xlabel("f1", fontsize=8)
    ax.set_ylabel("f2", fontsize=8)
    ax.set_zlabel("f3", fontsize=8)
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("NSGAII_WFG_3D_Fronts.png", dpi=300, bbox_inches='tight')
print("✅ Sauvegardé: NSGAII_WFG_3D_Fronts.png")
plt.close()

# ────── GRAPHIQUES DE PERFORMANCE ──────

# Graphiques Spread par problème
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

problems = ["WFG1", "WFG2", "WFG3", "WFG4", "WFG5", "WFG6", "WFG7", "WFG8", "WFG9"]
spread_2d_mean = [0.8351, 0.7458, 0.9907, 0.8302, 0.7491, 0.7688, 0.8498, 0.7656, 0.8414]
spread_3d_mean = [0.7337, 0.8774, 0.9234, 0.5853, 0.5624, 0.5713, 0.6415, 0.6046, 0.5770]

x = np.arange(len(problems))
width = 0.35

ax1.bar(x - width/2, spread_2d_mean, width, label='2D', color='steelblue', alpha=0.8)
ax1.bar(x + width/2, spread_3d_mean, width, label='3D', color='coral', alpha=0.8)
ax1.set_xlabel("Problem", fontweight='bold')
ax1.set_ylabel("Average Spread (Δ)", fontweight='bold')
ax1.set_title("Spread Metric Comparison", fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(problems)
ax1.legend()
ax1.grid(True, alpha=0.3, axis='y')

# Graphiques Temps par problème
time_2d_mean = [0.67, 0.54, 0.51, 0.58, 0.55, 0.57, 0.70, 0.54, 0.72]
time_3d_mean = [0.79, 0.71, 0.62, 0.75, 0.73, 0.78, 0.88, 0.76, 0.92]

ax2.bar(x - width/2, time_2d_mean, width, label='2D', color='steelblue', alpha=0.8)
ax2.bar(x + width/2, time_3d_mean, width, label='3D', color='coral', alpha=0.8)
ax2.set_xlabel("Problem", fontweight='bold')
ax2.set_ylabel("Average Time (s)", fontweight='bold')
ax2.set_title("Execution Time Comparison", fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(problems)
ax2.legend()
ax2.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig("NSGAII_WFG_Performance.png", dpi=300, bbox_inches='tight')
print("✅ Sauvegardé: NSGAII_WFG_Performance.png")
plt.close()

print("\n✅ Toutes les visualisations ont été générées!")

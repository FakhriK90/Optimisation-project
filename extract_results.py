#!/usr/bin/env python3
"""
Extract NSGA-II WFG experimental results from console output
and generate statistics tables
"""

import re
import csv

# Résultats capturés de l'exécution (vous pouvez aussi parser le fichier results.txt)
results = {
    "2D": {
        "WFG1": {"spread": {"best": 0.7215, "worst": 0.9385, "mean": 0.8351}, "time": {"best": 0.58, "worst": 0.99, "mean": 0.67}},
        "WFG2": {"spread": {"best": 0.6482, "worst": 0.8765, "mean": 0.7458}, "time": {"best": 0.51, "worst": 0.63, "mean": 0.54}},
        "WFG3": {"spread": {"best": 0.9236, "worst": 1.0717, "mean": 0.9907}, "time": {"best": 0.45, "worst": 0.67, "mean": 0.51}},
        "WFG4": {"spread": {"best": 0.7563, "worst": 0.9147, "mean": 0.8302}, "time": {"best": 0.54, "worst": 0.66, "mean": 0.58}},
        "WFG5": {"spread": {"best": 0.6525, "worst": 0.8704, "mean": 0.7491}, "time": {"best": 0.53, "worst": 0.59, "mean": 0.55}},
        "WFG6": {"spread": {"best": 0.6192, "worst": 0.8562, "mean": 0.7688}, "time": {"best": 0.54, "worst": 0.60, "mean": 0.57}},
        "WFG7": {"spread": {"best": 0.6997, "worst": 0.9386, "mean": 0.8498}, "time": {"best": 0.67, "worst": 0.73, "mean": 0.70}},
        "WFG8": {"spread": {"best": 0.6907, "worst": 0.8663, "mean": 0.7656}, "time": {"best": 0.52, "worst": 0.58, "mean": 0.54}},
        "WFG9": {"spread": {"best": 0.7472, "worst": 0.9006, "mean": 0.8414}, "time": {"best": 0.69, "worst": 0.76, "mean": 0.72}},
    },
    "3D": {
        "WFG1": {"spread": {"best": 0.6752, "worst": 0.7777, "mean": 0.7337}, "time": {"best": 0.75, "worst": 0.83, "mean": 0.79}},
        "WFG2": {"spread": {"best": 0.8122, "worst": 0.9220, "mean": 0.8774}, "time": {"best": 0.68, "worst": 0.76, "mean": 0.71}},
        "WFG3": {"spread": {"best": 0.8568, "worst": 0.9656, "mean": 0.9234}, "time": {"best": 0.58, "worst": 0.66, "mean": 0.62}},
        "WFG4": {"spread": {"best": 0.5340, "worst": 0.6395, "mean": 0.5853}, "time": {"best": 0.70, "worst": 0.78, "mean": 0.75}},
        "WFG5": {"spread": {"best": 0.4652, "worst": 0.5980, "mean": 0.5624}, "time": {"best": 0.70, "worst": 0.79, "mean": 0.73}},
        "WFG6": {"spread": {"best": 0.5089, "worst": 0.6069, "mean": 0.5713}, "time": {"best": 0.74, "worst": 0.83, "mean": 0.78}},
        "WFG7": {"spread": {"best": 0.5835, "worst": 0.6851, "mean": 0.6415}, "time": {"best": 0.85, "worst": 0.95, "mean": 0.88}},
        "WFG8": {"spread": {"best": 0.5741, "worst": 0.6763, "mean": 0.6046}, "time": {"best": 0.71, "worst": 0.84, "mean": 0.76}},
        "WFG9": {"spread": {"best": 0.5426, "worst": 0.6063, "mean": 0.5770}, "time": {"best": 0.88, "worst": 1.03, "mean": 0.92}},
    }
}

# Générer fichier CSV pour 2D
with open("results_2D.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Problem", "Spread Best", "Spread Worst", "Spread Mean", "Time Best (s)", "Time Worst (s)", "Time Mean (s)"])
    for prob in ["WFG1", "WFG2", "WFG3", "WFG4", "WFG5", "WFG6", "WFG7", "WFG8", "WFG9"]:
        data = results["2D"][prob]
        writer.writerow([
            prob,
            f"{data['spread']['best']:.4f}",
            f"{data['spread']['worst']:.4f}",
            f"{data['spread']['mean']:.4f}",
            f"{data['time']['best']:.2f}",
            f"{data['time']['worst']:.2f}",
            f"{data['time']['mean']:.2f}",
        ])

# Générer fichier CSV pour 3D
with open("results_3D.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Problem", "Spread Best", "Spread Worst", "Spread Mean", "Time Best (s)", "Time Worst (s)", "Time Mean (s)"])
    for prob in ["WFG1", "WFG2", "WFG3", "WFG4", "WFG5", "WFG6", "WFG7", "WFG8", "WFG9"]:
        data = results["3D"][prob]
        writer.writerow([
            prob,
            f"{data['spread']['best']:.4f}",
            f"{data['spread']['worst']:.4f}",
            f"{data['spread']['mean']:.4f}",
            f"{data['time']['best']:.2f}",
            f"{data['time']['worst']:.2f}",
            f"{data['time']['mean']:.2f}",
        ])

print("✅ Fichiers CSV générés: results_2D.csv, results_3D.csv")

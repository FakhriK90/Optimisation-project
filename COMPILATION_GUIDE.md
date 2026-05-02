# NSGA-II WFG Runner - Compilation Guide

## ⚠️ Problème: Incompatibilité de versions

Votre projet utilise **jmetal 4.5.2** (sources), mais le répertoire `Lib/` contient **jmetal 5.9** (JAR binaires).

### ❌ Mauvaise commande
```bash
javac -cp "lib/*" -d out src/projet/NSGAII_WFG_Runner.java
```
→ Cela compile avec jmetal 5.9, qui n'a pas les mêmes packages que le code source 4.5.2

### ✅ Bonne commande
```bash
javac -cp "out" -d out src/projet/NSGAII_WFG_Runner.java
```
→ Cela compile avec jmetal 4.5.2 compilé localement dans `out/`

## 🔧 Installation et utilisation

### Compilation
```bash
# Option 1 : Script automatique (Windows)
build.bat

# Option 2 : Compilation manuelle
# D'abord, compiler le framework jmetal (une seule fois)
javac -d out @sources.txt

# Puis compiler votre application
javac -cp "out" -d out src/projet/NSGAII_WFG_Runner.java
```

### Exécution
```bash
# Option 1 : Script automatique (Windows)
run.bat

# Option 2 : Exécution manuelle
java -cp "out" projet.NSGAII_WFG_Runner
```

## 📁 Structure des fichiers

```
out/                          ← Classes compilées (jmetal + votre code)
sources.txt                   ← Liste des fichiers source jmetal
build.bat                     ← Script de compilation
run.bat                       ← Script d'exécution
jmetal4.5.2.src/              ← Sources jmetal 4.5.2
src/projet/                   ← Votre code
Lib/                          ← JAR jmetal 5.9 (non utilisés)
referenceFronts/              ← Fronts de référence pour qualité
```

## 🐛 Correction appliquée

À la ligne 123 du fichier NSGAII_WFG_Runner.java :

**Avant :**
```java
QualityIndicator indicators = new QualityIndicator(null, refFrontFile);
double[][] front = indicators.utils_.readFront(funFile);
return indicators.getSpread(front);  // ❌ Erreur: getSpread attend SolutionSet, pas double[][]
```

**Après :**
```java
Spread spreadIndicator = new Spread();
double[][] front = spreadIndicator.utils_.readFront(funFile);
double[][] trueFront = spreadIndicator.utils_.readFront(refFrontFile);
return spreadIndicator.spread(front, trueFront, objectives);  // ✅ Correct: spread attend double[][]
```

## ℹ️ Notes

- Les sources jmetal 4.5.2 contiennent 679 fichiers, dont 345 fichiers Java valides (les autres sont des métadonnées macOS)
- Le répertoire `out/` est créé automatiquement lors de la compilation
- `sources.txt` contient la liste pré-filtrée de tous les fichiers source jmetal 4.5.2

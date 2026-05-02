package projet;

import jmetal.core.*;
import jmetal.metaheuristics.nsgaII.*;
import jmetal.operators.crossover.*;
import jmetal.operators.mutation.*;
import jmetal.operators.selection.*;
import jmetal.problems.WFG.*;
import jmetal.qualityIndicator.*;
import jmetal.util.*;

import java.io.*;
import java.util.*;

import org.uma.jmetal.algorithm.Algorithm;
import org.uma.jmetal.algorithm.multiobjective.nsgaii.NSGAII;
import org.uma.jmetal.operator.Operator;
import org.uma.jmetal.problem.Problem;
import org.uma.jmetal.problem.multiobjective.wfg.WFG1;
import org.uma.jmetal.problem.multiobjective.wfg.WFG2;
import org.uma.jmetal.problem.multiobjective.wfg.WFG3;
import org.uma.jmetal.problem.multiobjective.wfg.WFG4;
import org.uma.jmetal.problem.multiobjective.wfg.WFG5;
import org.uma.jmetal.problem.multiobjective.wfg.WFG6;
import org.uma.jmetal.problem.multiobjective.wfg.WFG7;
import org.uma.jmetal.problem.multiobjective.wfg.WFG8;
import org.uma.jmetal.problem.multiobjective.wfg.WFG9;
import org.uma.jmetal.qualityindicator.impl.Spread;
import org.uma.jmetal.solution.Solution;

public class NSGAII_WFG_Runner {

    static final int MAX_EVALUATIONS = 50000;
    static final int RUNS = 10;
    static final int POP_2OBJ = 100;
    static final int POP_3OBJ = 150;

    public static void main(String[] args) throws Exception {

        System.out.println("╔══════════════════════════════════════════╗");
        System.out.println("║  NSGA-II | WFG Benchmarks | Spread (Δ)  ║");
        System.out.println("╚══════════════════════════════════════════╝");

        // ── 2 objectifs ──
        System.out.println("\n════════ 2 OBJECTIFS (archive = 100) ════════");
        for (int i = 1; i <= 9; i++) {
            runExperiment("WFG" + i, 2, POP_2OBJ);
        }

        // ── 3 objectifs ──
        System.out.println("\n════════ 3 OBJECTIFS (archive = 150) ════════");
        for (int i = 1; i <= 9; i++) {
            runExperiment("WFG" + i, 3, POP_3OBJ);
        }
    }

    static void runExperiment(String problemName, int objectives, int popSize) throws Exception {

        double[] spreadValues = new double[RUNS];
        double[] timeValues   = new double[RUNS];

        for (int run = 0; run < RUNS; run++) {

            // 1) Créer le problème WFG
            Problem problem = createWFGProblem(problemName, objectives);

            // 2) Créer l'algorithme NSGA-II
            Algorithm algorithm = new NSGAII(problem);

            // 3) Paramètres de l'algorithme
            algorithm.setInputParameter("populationSize", popSize);
            algorithm.setInputParameter("maxEvaluations", MAX_EVALUATIONS);

            // 4) Opérateur de croisement SBX
            HashMap<String, Object> crossoverParams = new HashMap<>();
            crossoverParams.put("probability", 0.9);
            crossoverParams.put("distributionIndex", 20.0);
            Operator crossover = CrossoverFactory.getCrossoverOperator(
                "SBXCrossover", crossoverParams);

            // 5) Opérateur de mutation polynomiale
            HashMap<String, Object> mutationParams = new HashMap<>();
            mutationParams.put("probability", 1.0 / problem.getNumberOfVariables());
            mutationParams.put("distributionIndex", 20.0);
            Operator mutation = MutationFactory.getMutationOperator(
                "PolynomialMutation", mutationParams);

            // 6) Opérateur de sélection par tournoi binaire
            HashMap<String, Object> selectionParams = new HashMap<>();
            Operator selection = SelectionFactory.getSelectionOperator(
                "BinaryTournament2", selectionParams);

            // 7) Ajouter les opérateurs
            algorithm.addOperator("crossover", crossover);
            algorithm.addOperator("mutation",  mutation);
            algorithm.addOperator("selection", selection);

            // 8) Lancer + mesurer le temps
            long startTime = System.currentTimeMillis();
            SolutionSet population = algorithm.execute();
            long endTime = System.currentTimeMillis();

            timeValues[run] = (endTime - startTime) / 1000.0;

            // 9) Sauvegarder le front trouvé (objectifs seulement)
            String funFile = "FUN_" + problemName + "_" + objectives + "obj_run" + run + ".tsv";
            saveObjectives(population, funFile, objectives);

            // 10) Calculer Spread
            String refFrontFile = "referenceFronts/WFG." + objectives + "D/" + problemName + "." + objectives + "D.pf";
            spreadValues[run] = computeSpread(funFile, refFrontFile, objectives);
        }

        // 11) Afficher les statistiques
        printStats(problemName, objectives, spreadValues, timeValues);
    }

    static Problem createWFGProblem(String name, int objectives) throws Exception {
        int k = (objectives == 2) ? 4 : 2 * (objectives - 1);
        int l = 20;
        int variables = k + l;

        switch (name) {
            case "WFG1": return new WFG1("Real", variables, objectives, k);
            case "WFG2": return new WFG2("Real", variables, objectives, k);
            case "WFG3": return new WFG3("Real", variables, objectives, k);
            case "WFG4": return new WFG4("Real", variables, objectives, k);
            case "WFG5": return new WFG5("Real", variables, objectives, k);
            case "WFG6": return new WFG6("Real", variables, objectives, k);
            case "WFG7": return new WFG7("Real", variables, objectives, k);
            case "WFG8": return new WFG8("Real", variables, objectives, k);
            case "WFG9": return new WFG9("Real", variables, objectives, k);
            default: throw new IllegalArgumentException("Problème inconnu : " + name);
        }
    }

    static void saveObjectives(SolutionSet population, String filename, int objectives) {
        try (PrintWriter writer = new PrintWriter(new FileWriter(filename))) {
            for (int i = 0; i < population.size(); i++) {
                Solution solution = population.get(i);
                StringBuilder line = new StringBuilder();
                for (int j = 0; j < objectives; j++) {
                    line.append(solution.getObjective(j)).append(" ");
                }
                writer.println(line.toString().trim());
            }
        } catch (Exception e) {
            System.err.println("Erreur lors de la sauvegarde: " + filename);
            e.printStackTrace();
        }
    }

    static double computeSpread(String funFile, String refFrontFile, int objectives) {
        try {
            // Vérifier que les fichiers existent
            java.io.File funFileObj = new java.io.File(funFile);
            java.io.File refFileObj = new java.io.File(refFrontFile);
            
            if (!refFileObj.exists()) {
                System.err.println("⚠️  Fichier absent: " + refFileObj.getAbsolutePath());
                return -1.0;
            }
            
            Spread spreadIndicator = new Spread();
            double[][] front = spreadIndicator.utils_.readFront(funFile);
            double[][] trueFront = spreadIndicator.utils_.readFront(refFrontFile);
            
            if (front == null || trueFront == null) {
                return -1.0;
            }
            
            return spreadIndicator.spread(front, trueFront, objectives);
        } catch (Exception e) {
            System.err.println("⚠️  Erreur: " + refFrontFile);
            e.printStackTrace();
            return -1.0;
        }
    }

    static void printStats(String problemName, int objectives,
                           double[] spreadValues, double[] timeValues) {

        double spreadBest  = Double.MAX_VALUE;
        double spreadWorst = -Double.MAX_VALUE;
        double spreadSum   = 0.0;
        double timeBest    = Double.MAX_VALUE;
        double timeWorst   = -Double.MAX_VALUE;
        double timeSum     = 0.0;

        for (int i = 0; i < RUNS; i++) {
            if (spreadValues[i] >= 0) {
                if (spreadValues[i] < spreadBest)  spreadBest  = spreadValues[i];
                if (spreadValues[i] > spreadWorst) spreadWorst = spreadValues[i];
                spreadSum += spreadValues[i];
            }
            if (timeValues[i] < timeBest)  timeBest  = timeValues[i];
            if (timeValues[i] > timeWorst) timeWorst = timeValues[i];
            timeSum += timeValues[i];
        }

        double spreadMean = spreadSum / RUNS;
        double timeMean   = timeSum   / RUNS;

        System.out.printf("\n[%s — %d objectifs]\n", problemName, objectives);
        System.out.println("  ┌────────────────────────────────────────────────────┐");
        System.out.printf ("  │ Spread → Best: %.4f | Worst: %.4f | Mean: %.4f │\n",
                            spreadBest, spreadWorst, spreadMean);
        System.out.printf ("  │ Temps  → Best: %.2fs | Worst: %.2fs | Mean: %.2fs │\n",
                            timeBest, timeWorst, timeMean);
        System.out.println("  └────────────────────────────────────────────────────┘");
    }
}
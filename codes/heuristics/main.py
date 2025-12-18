from codes.io.load import load_json
from codes.io.write import txt_save

from codes.heuristics.run import LogAnalyzer
from codes.heuristics.tabu import TabuSearch
from codes.heuristics.pso import PSO
from codes.heuristics.genetic import Genetic

def main():
    data = load_json()
    
    analyzer = LogAnalyzer(data)
    features = analyzer.get_features()
    iterations = 50
    
    ts = TabuSearch(features)
    ts_result = ts.search(iterations=iterations)
    
    pso = PSO(features)
    pso_result = pso.optimize(iterations=iterations)
    
    ga = Genetic(features)
    ga_result = ga.optimize(generations=iterations)
    
    txt_save("results/ts_perf.txt", [f"{d['iter']} {d['score']:.6f}" for d in ts_result['performance']])
    txt_save("results/pso_perf.txt", [f"{d['iter']} {d['score']:.6f}" for d in pso_result['performance']])
    txt_save("results/ga_perf.txt", [f"{d['gen']} {d['score']:.6f}" for d in ga_result['performance']])

if __name__ == "__main__":
    main()

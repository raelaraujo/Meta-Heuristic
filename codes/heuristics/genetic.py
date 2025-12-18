import random

class Genetic:
    def __init__(self, features):
        self.features = features
    
    def evaluate(self, individual):
        total = 0
        for ftr in self.features:
            score = (individual[0] * ftr['fail_rate'] + 
                     individual[1] * ftr['unique_users'] / 10 +
                     individual[2] * ftr['attempts'] / 20)
            total += score
        return -total # - -> +
    
    def optimize(self, pop_size = 15, generations = 30):
        population = []
        for _ in range(pop_size):
            ind = [random.random() for _ in range(3)]
            total = sum(ind)
            population.append([x/total for x in ind])
        
        best = population[0].copy()
        best_score = self.evaluate(best)
        results = []
        
        for gen in range(generations):
            scores = [self.evaluate(ind) for ind in population]
            
            max_score = max(scores)
            if max_score > best_score:
                best_score = max_score
                best = population[scores.index(max_score)].copy()
            
            new_pop = [best.copy()]
            
            while len(new_pop) < pop_size:
                candidates = random.sample(list(zip(population, scores)), 3)
                winner = max(candidates, key=lambda x: x[1])[0]

                if random.random() < 0.7:
                    parent2 = max(random.sample(list(zip(population, scores)), 3), 
                                key=lambda x: x[1])[0]
                    alpha = random.random()
                    child = [alpha * winner[i] + (1-alpha) * parent2[i] 
                            for i in range(3)]
                    
                    total = sum(child)
                    child = [c/total for c in child]
                else:
                    child = winner.copy()
                
                if random.random() < 0.2:
                    idx = random.randint(0, 2)
                    child[idx] = max(0.1, min(1.0, child[idx] + random.uniform(-0.3, 0.3)))
                    total = sum(child)
                    child = [c/total for c in child]
                
                new_pop.append(child)
            
            population = new_pop
            results.append({'gen': gen, 'score': best_score})
        
        return {'performance': results}

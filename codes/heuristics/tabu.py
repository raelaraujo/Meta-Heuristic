import random

class TabuSearch:
    def __init__(self, features):
        self.features = features
        self.tabu = []
    
    def evaluate(self, weights):
        total = 0
        for ftr in self.features:
            score = (weights[0] * ftr['fail_rate'] + 
                     weights[1] * ftr['unique_users'] / 10 +
                     weights[2] * ftr['attempts'] / 20)
            total += score
        return -total
    
    def search(self, iterations = 30):
        wei = [0.4, 0.3, 0.3]
        best = wei.copy()
        best_score = self.evaluate(best)
        results = []
        
        for i in range(iterations):
            neighbor = wei.copy()
            idx = random.randint(0, 2)
            neighbor[idx] = max(0.1, min(1.0, neighbor[idx] +
                                              random.uniform(-0.2, 0.2)))
            
            total = sum(neighbor)
            neighbor = [n/total for n in neighbor]
            
            if neighbor not in self.tabu:
                score = self.evaluate(neighbor)
                
                if score > best_score:
                    best = neighbor.copy()
                    best_score = score
                
                wei = neighbor.copy()
                self.tabu.append(wei.copy())
                
                if len(self.tabu) > 5:
                    self.tabu.pop(0)
            
            results.append({'iter': i, 'score': best_score})
        
        return {'performance': results}

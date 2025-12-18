import random

class PSO: # particle swarm otimization
    def __init__(self, features):
        self.features = features
    
    def evaluate(self, position):
        total = 0
        for ftr in self.features:
            score = (position[0] * ftr['fail_rate'] +
                     position[1] * ftr['unique_users'] / 8 +
                     position[2] * ftr['attempts'] / 15)
            total += score
        return -total
    
    def optimize(self, particles = 10, iterations = 30):
        particles_list = []
        for _ in range(particles):
            par = [random.random() for _ in range(3)]
            total = sum(par)
            particles_list.append({
                'pos': [x/total for x in par],
                'vel': [random.uniform(-0.1, 0.1) for _ in range(3)],
                'best': None,
                'best_score': None
            })
        
        gbest = particles_list[0]['pos'].copy()
        gbest_score = self.evaluate(gbest)        
        results = []
        
        for iter in range(iterations):
            for par in particles_list:
                score = self.evaluate(par['pos'])
                
                if par['best_score'] is None or score > par['best_score']:
                    par['best'] = par['pos'].copy()
                    par['best_score'] = score
                
                if score > gbest_score:
                    gbest = par['pos'].copy()
                    gbest_score = score
            
            for par in particles_list:
                for i in range(3):
                    par['vel'][i] = (0.5 * par['vel'][i] + 
                                   random.random() * (par['best'][i] - par['pos'][i]) +
                                   random.random() * (gbest[i] - par['pos'][i]))
                    
                    par['pos'][i] += par['vel'][i]
                    par['pos'][i] = max(0.1, min(1.0, par['pos'][i]))
                
                total = sum(par['pos'])
                par['pos'] = [x/total for x in par['pos']]
            
            results.append({'iter': iter, 'score': gbest_score})
        
        return {'performance': results}

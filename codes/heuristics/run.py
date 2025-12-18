class LogAnalyzer:
    def __init__(self, logs):
        self.logs = logs
        self.ip_data = {}
        self._analyze()
    
    def _analyze(self):
        for log in self.logs:
            ip = log['src_ip']
            if ip not in self.ip_data:
                self.ip_data[ip] = {
                    'attempts': 0,
                    'fails': 0,
                    'success': 0,
                    'users': set(),
                    'last_time': None
                }
            
            data = self.ip_data[ip]
            data['attempts'] += 1
            data['users'].add(log['username'])
            
            if log['status'] == 401:
                data['fails'] += 1
            else:
                data['success'] += 1
    
    def get_features(self):
        features = []
        for ip, data in self.ip_data.items():
            fail_rate = data['fails'] / max(data['attempts'], 1)
            unique_users = len(data['users'])
            
            features.append({
                'ip': ip,
                'fail_rate': fail_rate,
                'unique_users': unique_users,
                'attempts': data['attempts'],
                'score': (fail_rate * 0.7 + unique_users * 0.3)
            })
        
        return features

"""
Project: NetTrace-80 | Component: Engine
ELI5: The machine that sorts the good visitors from the bad visitors.
"""
import pandas as pd

class LogAnalyzer:
    def __init__(self, file_path):
        # Open the notebook and tell it to look at the 'timestamp' as a clock
        self.df = pd.read_csv(file_path)
        self.df['timestamp'] = pd.to_datetime(self.df['timestamp'])

    def clean_data(self):
        # ELI5: If we don't know how fast a page loaded, just guess it was 'medium' speed
        middle_speed = self.df['latency_ms'].median()
        self.df['latency_ms'] = self.df['latency_ms'].fillna(middle_speed)

    def detect_brute_force(self, threshold=30):
        # ELI5: Look for people who got the 'Wrong Password' (401) over and over
        wrong_passwords = self.df[self.df['status'] == 401]
        counts = wrong_passwords['source_ip'].value_counts()
        # Only keep the ones who tried more than 30 times
        return counts[counts > threshold]

    def detect_traversal_attempts(self):
        # ELI5: Look for people trying to peek into secret folders (like 'passwd')
        secrets = ['/etc/', '/config', '/wp-admin']
        return self.df[self.df['endpoint'].str.contains('|'.join(secrets), na=False)]

    def get_slow_endpoints(self):
        # ELI5: Group pages by name and find the average loading speed
        return self.df.groupby('endpoint')['latency_ms'].mean().sort_values(ascending=False)
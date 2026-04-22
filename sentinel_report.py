"""
Project: NetTrace-80 | Component: Report
ELI5: The manager who reads the Engine's notes and tells you the results.
"""
from sentinel_engine import LogAnalyzer

def main():
    print("\n[START] 🛡️ Initializing NetTrace-80 Security System...")
    
    # Initialize
    analyzer = LogAnalyzer("access_logs.csv")
    analyzer.clean_data()
    
    print("\n[ANALYSIS] 🔍 Searching for hackers and problems...")
    
    # 1. Brute Force (The Fix we just did)
    print("-> Checking for people guessing passwords...")
    attackers = analyzer.detect_brute_force()
    if not attackers.empty:
        print("!!! ALERT: Found potential hackers!")
        # Turning it from a list into a clean Table
        attack_table = attackers.reset_index()
        attack_table.columns = ['Bad IP Address', 'Failed Logins']
        print(attack_table.to_string(index=False)) # index=False hides the row numbers
    else:
        print("-> No password guessers found.")

    # 2. Path Traversal
    print("\n-> Checking if anyone tried to look at secret folders...")
    snooping = analyzer.detect_traversal_attempts()
    if not snooping.empty:
        print(f"!!! ALERT: Found {len(snooping)} attempts to peek at secrets.")
        # Just show the first few suspects clearly
        snoop_table = snooping[['source_ip', 'endpoint']].head()
        snoop_table.columns = ['Suspect IP', 'Folder they tried to see']
        print(snoop_table.to_string(index=False))
    else:
        print("-> No one is snooping in secret folders.")

    # 3. Slow Pages
    print("\n-> Calculating which pages are loading the slowest...")
    slow_series = analyzer.get_slow_endpoints().head(3)
    # Turn the slow list into a pretty table
    slow_table = slow_series.reset_index()
    slow_table.columns = ['Page Name', 'Average Wait (ms)']
    print(slow_table.to_string(index=False))

    print("\n[FINISH] ✅ Security Audit Complete. You are safe for now.")

if __name__ == '__main__':
    main()
# NetTrace-80: Security Information & Event Management (SIEM) Lite
**An 80/20 Approach to Automated Log Analysis and Threat Detection**

NetTrace-80 is a streamlined log analysis framework designed to process high-volume server access logs, identify security anomalies, and generate actionable intelligence. This project demonstrates the efficiency of the **Pandas** library in performing complex ETL (Extract, Transform, Load) and forensic analysis tasks.

---

## 💼 Core Competencies Demonstrated
* **Automated Threat Hunting:** Algorithmic detection of Brute Force and Directory Traversal patterns.
* **Data Integrity Auditing:** Systematic identification and remediation of null values and data corruption.
* **Aggregated Forensics:** Statistical analysis of server latency and response code distribution.
* **Professional Environment Management:** Deployment via virtual environments and dependency versioning.

---

## 🛠️ Technical Architecture & Workflow

The system is architected into four modular components to ensure separation of concerns:

| Component | Logic | Objective |
| :--- | :--- | :--- |
| `logs_generator.py` | Synthetic Data Simulation | Generates 2,500+ log entries with injected malicious patterns. |
| `discovery.py` | Data Integrity Audit | Performs a primary "Sanity Check" on schema and missing values. |
| `sentinel_engine.py` | Analysis Engine | Core logic using Vectorized String Operations and Boolean Masking. |
| `sentinel_report.py` | Reporting Layer | Generates a high-level Security Incident Report (SIR). |

---

## 🚀 Deployment & Execution

### 1. Environment Initialization
```bash
# Initialize isolated Python environment
python -m venv env

# Activate environment
# Windows:
.\env\Scripts\activate
# Mac/Linux:
source env/bin/activate

# Install dependencies
pip install -r requirements.txt
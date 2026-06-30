# 🔍 Security Log Analyzer & Threat Detection

A Python-based security analytics tool developed to automate log parsing and detect potential cyber threats, such as **Brute-Force attacks**, within authentication files.

---

## 🚀 Overview

In cybersecurity operations, monitoring system logs is critical for early threat detection. This project simulates the workflow of a Security Operations Center (SOC) analyst by scanning system logs (`auth.log`), counting authentication failures, and automatically flagging malicious IP addresses that exceed security thresholds.

### 🛡️ Core Features
* **Automated Log Parsing:** Reads and processes system logs line by line.
* **Pattern Matching:** Utilizes Regular Expressions (Regex) to extract critical security metadata (IP addresses, failure warnings).
* **Threat Intelligence Logic:** Evaluates authentication failure counts per IP.
* **Real-time Alerting:** Generates critical alerts when an IP exceeds 3 failed attempts (Indicating a Brute-Force attack pattern).

---

## 📊 Technical Stack & Tools
* **Language:** Python 3
* **Libraries:** `re` (Regular Expressions), `collections` (Counter for metrics)
* **Environment:** Linux-style log files (`auth.log`)

---

## 🛠️ How to Run & Sample Output

1. Ensure you have Python installed on your machine.
2. Clone the repository and navigate to the folder.
3. Run the analysis script:
   ```bash
   python analyzer.py
   ```

### 🖥️ Expected Terminal Output:
```text
==================================================
🔍 INICIANDO ANÁLISE DE LOGS DE SEGURANÇA...
==================================================
📊 Total de tentativas de login falhas detectadas: 5

🚨 VERIFICANDO SUSPEITAS DE ATAQUE DE FORÇA BRUTA (MÁX 3 TENTATIVAS):
--------------------------------------------------
🔥 ALERTA VERMELHO: O IP falhou 4 vezes consecutivas! Possível ataque direcionado.
⚠️ Atividade suspeita menor: IP falhou 1 vez(es).
==================================================
```

---

## 📈 Multidisciplinary Integration
This project highlights the intersection of **Information Technology (Data Analytics)** and **Cybersecurity Compliance** by turning raw, unstructured log data into actionable security intelligence.

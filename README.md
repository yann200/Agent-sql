# 🧠 Agent SQL Chatbot  
Un chatbot intelligent capable de transformer des questions en langage naturel en requêtes SQL, d’interroger automatiquement une base de données, puis de générer une réponse claire et contextualisée pour l’utilisateur.

!["architecture](img/diagram_architecture.png)


---

## 🚀 Objectif du projet
Ce projet démontre comment un LLM peut être utilisé comme **agent autonome** pour :
1. Comprendre une question utilisateur,
2. La traduire en requête SQL valide,
3. Interroger une base de données alimentée par des fichiers CSV, Excel ou SQL,
4. Interpréter les résultats,
5. Générer une réponse finale compréhensible par un humain.

Il s’agit d’un exemple concret de **NL → SQL → DB → LLM → Réponse**, utile pour :
- les assistants data,
- les interfaces conversationnelles pour bases de données,
- les dashboards intelligents,
- les systèmes de BI augmentés par IA.

---

## 🧩 Architecture

### 🔹 1. **LLM — Natural Language Understanding**
Le LLM reçoit la question utilisateur et :
- analyse l’intention,
- identifie les tables pertinentes,
- génère une requête SQL sécurisée et optimisée.

### 🔹 2. **Base de données**
La base est alimentée automatiquement à partir de :
- fichiers **CSV**,
- fichiers **Excel (.xlsx)**,
- fichiers **SQL** (exports ou scripts d’initialisation).

Un script d’ingestion convertit ces sources en tables SQL prêtes à l’emploi.

### 🔹 3. **Exécution SQL**
La requête générée par le LLM est exécutée dans la base.  
Les résultats sont renvoyés sous forme de tableau brut.

### 🔹 4. **LLM — Interprétation & Réponse**
Le LLM reçoit les résultats et :
- les analyse,
- les reformule,
- génère une réponse claire, concise et contextualisée pour l’utilisateur final.

---

## 🛠️ Technologies utilisées
- **Python**
- **LLM (OpenAI / Anthropic / autre selon configuration)**
- **SQLite / PostgreSQL** (au choix)
- **Pandas** pour l’ingestion CSV/Excel
- **SQLAlchemy** pour l’abstraction BD
- **FastAPI / Streamlit** (optionnel selon ton interface)

---

### Steps

1. prepare sql database
 install sql lite:
 sudo apt install sqlite3

 create sql database:
sqlite3 data/sqldb.db

ajout des donnees dans la base:
.read data/sql/chinook_sqlite.sql




# 🌾 Projeto FarmTech Solutions — Fase 3 (FIAP IA)

## 🎯 Objetivo
Simular a coleta e armazenamento de dados de sensores agrícolas em um sistema inteligente de irrigação, utilizando Python para coleta, JSON/CSV para exportação e banco de dados Oracle para persistência e análise.  

---

## 🧠 Funcionalidades
- Cadastro, listagem, atualização e exclusão de culturas agrícolas  
- Coleta de dados automática (simulada por sensores) e manual  
- Exportação de dados para arquivos JSON e CSV  
- Gravação dos dados no banco Oracle Cloud via `cx_Oracle`  
- Consultas SQL no Oracle SQL Developer para análise e exploração  

---

##  Tecnologias Utilizadas
- **Python 3**
- **Bibliotecas:** `json`, `random`, `cx_Oracle`, `os`
- **Banco de Dados:** Oracle Cloud (SQL Developer)
- **GitHub** para versionamento e entrega do projeto  

---

## 🗂️ Estrutura do Projeto
FarmTech-Solutions-Fase3/
├── FarmTech.py
├── dados_solo.json
├── dados_solo.csv
├── Relatorio_Fase3_TiagoCarvalho.pdf
├── prints/
│ ├── conexao_oracle.png
│ ├── tabela_dadossensores.png
│ └── consultas_sql.png
└── README.md



---

##  Consultas SQL Realizadas
```sql
-- 1. Ver todas as culturas cadastradas
SELECT * FROM DADOSENSORES;

-- 2. Contar quantas culturas estão com irrigação ligada
SELECT COUNT(*) AS CULTURAS_IRRIGADAS
FROM DADOSENSORES
WHERE IRRIGACAO = 'Ligada';

-- 3. Calcular a média de umidade e pH
SELECT ROUND(AVG(UMIDADE), 2) AS MEDIA_UMIDADE,
       ROUND(AVG(PH), 2) AS MEDIA_PH
FROM DADOSENSORES;

-- 4. Listar culturas com irrigação desligada
SELECT CULTURA, UMIDADE, PH
FROM DADOSENSORES
WHERE IRRIGACAO = 'Desligada';

-- 5. Ordenar as culturas por menor umidade
SELECT CULTURA, UMIDADE
FROM DADOSENSORES
ORDER BY UMIDADE ASC;


Conexão bem-sucedida com o banco Oracle

Importação dos dados coletados

Execução das consultas SQL e resultados exibidos

📄 Relatório Completo
O relatório detalhado com prints e explicações está disponível neste repositório:
📘 Relatorio_Fase3_TiagoCarvalho.pdf



👨‍💻 Autor
Tiago Carvalho
📚 Curso de Inteligência Artificial — FIAP
📅 Fase 3 — Projeto FarmTech Solutions



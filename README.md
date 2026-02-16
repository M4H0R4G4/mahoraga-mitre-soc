# 🧠 Mahoraga MITRE SOC Platform

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![Docker](https://img.shields.io/badge/Container-Docker-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-red)

Uma plataforma interativa baseada no framework **MITRE ATT&CK** para
simulação de técnicas ofensivas, detecção e análise de risco em ambiente
estilo SOC.

> ⚔️ System Adapting to Threats

------------------------------------------------------------------------

## 📸 Preview

### 🔐 Login Interface

![Login Preview](static/images/login_preview.png)

### 📊 Dashboard SOC

![Dashboard Preview](static/images/dashboard_preview.png)

------------------------------------------------------------------------

## 🚀 Features

-   📊 Risk Score dinâmico (Gauge Chart)
-   🟢🔴 Indicadores visuais de detecção
-   🧠 Heatmap estilo MITRE Navigator
-   📡 Timeline da Cyber Kill Chain
-   🔐 Autenticação com hash seguro
-   🐳 Deploy com Docker + Gunicorn
-   🎨 Tema visual Red/Black (alto contraste)

------------------------------------------------------------------------

## 🏗️ Estrutura do Projeto

mahoraga-mitre-soc/ ├── app.py ├── detection.py ├── techniques.py ├──
requirements.txt ├── Dockerfile ├── templates/ ├── static/ └── README.md

------------------------------------------------------------------------

## 🛠️ Stack Tecnológica

-   Python 3.11
-   Flask
-   Gunicorn
-   Docker
-   Chart.js
-   HTML5 + CSS3

------------------------------------------------------------------------

## 🔐 Credenciais padrão

Username: socadmin\
Password: mitre123

------------------------------------------------------------------------

## 🐳 Docker

Build:

docker build -t mahoraga-soc .

Run:

docker run -p 10000:10000 mahoraga-soc

Acesse:

http://localhost:10000

------------------------------------------------------------------------

## 🚀 Deploy no Render

1.  Suba no GitHub\
2.  Crie novo Web Service\
3.  Selecione Docker\
4.  Deploy automático

------------------------------------------------------------------------

## 📊 Roadmap

-   [ ] PostgreSQL
-   [ ] RBAC
-   [ ] API REST
-   [ ] Exportação de relatório PDF
-   [ ] Logs persistentes

------------------------------------------------------------------------

## 📜 License

MIT License - veja arquivo LICENSE para detalhes.

------------------------------------------------------------------------

## 👨‍💻 Autor

Matheus Costa Silva\
Cybersecurity \| Blue Team \| AppSec

⭐ Se esse projeto foi útil, considere deixar uma estrela!

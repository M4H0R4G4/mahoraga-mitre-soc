# Mahoraga MITRE SOC Platform

![Painel do laboratório Mahoraga: indicadores de detecção e visualizações de risco](static/images/dashboard_preview.png)

**Projeto de portfólio Blue Team | Laboratório de triagem SOC | Matheus Costa Silva**

## O problema

Um alerta isolado diz pouco sobre um incidente. Criei o Mahoraga para praticar a leitura de sinais em um painel: partir de um indicador de detecção, entender a técnica associada no MITRE ATT&CK e situá-la em uma linha do tempo. O painel é didático; não é um SIEM de produção nem confirma comprometimento sozinho.

## O que implementei

- **Painel de risco e detecção:** indicador de risco e sinalização visual das detecções do laboratório.
- **Mapa de técnicas:** visualização inspirada no MITRE ATT&CK Navigator para contextualizar o alerta.
- **Linha do tempo:** visualização da Cyber Kill Chain para organizar as etapas do cenário.
- **Aplicação web:** Python, Flask e Chart.js, com Gunicorn e empacotamento em Docker.

## Como eu leria um alerta

**Exemplo hipotético:** o painel sinaliza execução incomum de PowerShell em uma estação. Eu usaria a técnica associada como ponto de partida, não como veredito. Conferiria o processo de origem, o horário e se existe uma explicação legítima, como uma rotina administrativa. Se o padrão continuasse sem explicação, documentaria a linha do tempo e escalaria para investigação. A validação em logs ocorreria fora do painel; este exemplo não representa uma detecção real.

## Estrutura e escopo

`app.py` é a aplicação Flask; `detection.py` e `techniques.py` dão suporte ao laboratório. As interfaces ficam em `templates/` e `static/`. O `Dockerfile` empacota a aplicação.

Use apenas em ambiente isolado, sem dados de clientes nem exposição pública. Revise a autenticação e a configuração de execução antes de qualquer implantação. PostgreSQL, controle de acesso por função, API, exportação de relatórios e logs persistentes são itens de roadmap, não recursos da versão atual.

Licença indicada pelo projeto: MIT.

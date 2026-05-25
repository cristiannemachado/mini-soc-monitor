
---

# `mini-soc-monitor/README.md`

```md
# Mini SOC Log Monitor

Sistema de monitorização contínua de logs para deteção de eventos suspeitos e geração de alertas em tempo real.

---

## Sobre o projeto

Projeto desenvolvido com foco em Blue Team e Security Operations Center (SOC).

Monitoriza ficheiros de log em tempo real e identifica eventos potencialmente suspeitos relacionados com autenticação, acessos indevidos e atividades anómalas.

---

## Tecnologias

- Python 3
- Log Analysis
- Security Monitoring
- Threat Detection

---

## Funcionalidades

- leitura contínua de logs
- deteção baseada em palavras-chave
- alertas em tempo real
- geração de ficheiro de alertas
- análise básica de incidentes

---

## Eventos monitorizados

- failed password
- authentication failure
- invalid user
- sudo
- unauthorized access

---

## Estrutura

```bash
mini-soc-monitor/
├── log_monitor.py
├── system.log
├── alerts.log
└── README.md

Como executar
git clone https://github.com/SEU-USUARIO/mini-soc-monitor.git
cd mini-soc-monitor
python log_monitor.py
Exemplo
[ALERT] Suspicious event detected -> Failed password for admin from 192.168.1.25
Objetivo

Desenvolvido para prática de:

SOC Operations
Blue Team
Log Monitoring
Threat Detection
Incident Analysis
Melhorias futuras
integração com email alerts
webhook notifications
dashboard web
parsing avançado de logs
severidade por evento
Autora

Cristiane Machado

Técnica Especialista em Cibersegurança
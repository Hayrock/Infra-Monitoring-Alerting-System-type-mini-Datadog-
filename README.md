# Sentinel Monitor

## Description

Sentinel Monitor est un système de monitoring Linux capable de surveiller l’état d’une machine, analyser ses logs et déclencher des alertes en cas d’anomalie.

Ce projet simule un outil de supervision utilisé en environnement DevOps / Sysadmin.

---

## Objectifs

- Surveiller CPU / RAM / disque
- Vérifier l’état des services réseau
- Parser les logs système
- Détecter des comportements suspects
- Envoyer des alertes (CLI / fichier / webhook)

---

## Cas réel

En entreprise, ce type d’outil permet de :

- détecter les crashs de services
- surveiller l’infrastructure Linux
- anticiper les incidents
- réagir rapidement aux attaques (ex: brute force SSH)

---

## Compétences développées

- Python avancé (multiprocessing, parsing)
- Administration Linux
- Monitoring système
- Analyse de logs
- Réseau (ports, services)
- Sécurité basique

---

## Technologies

- Python (`psutil`, `socket`, `subprocess`, `re`)
- Bash
- systemd
- Docker

---

## Concepts clés

- Monitoring système
- Parsing de logs
- Sockets réseau
- Services Linux (daemon)
- Alerting

---

## Implémentation

### 1. Monitoring système

- CPU / RAM → `psutil`
- Disque → `shutil` / `os`
- Processus actifs

### 2. Scan réseau

- Vérification ports ouverts (`socket`)
- Fallback avec `netcat`

### 3. Analyse des logs

- `/var/log/auth.log`
- `/var/log/syslog`

### 4. Détection anomalies

- CPU > 80%
- Tentatives SSH répétées
- Service down

### 5. Alerting

- affichage CLI
- logs fichier
- webhook HTTP

---

## Architecture

```
sentinel-monitor/
├── agent/
│ ├── monitor.py
│ ├── network.py
│ └── logs.py
├── alert/
│ └── alert_manager.py
├── config/
│ └── config.yaml
├── docker/
│ └── Dockerfile
└── systemd/
└── sentinel.service
```

---

## Choix techniques

### Python

- `psutil` → métriques système
- `socket` → tests réseau
- `re` → parsing logs

### Linux

- `systemctl` → service daemon
- `journalctl` → logs système
- `cron` (optionnel)

---

## Docker

### Pourquoi

- Simuler plusieurs machines
- Tester réseau isolé

### Architecture

- 1 conteneur monitoring
- 1 conteneur cible

---

## Administration Système & Réseau

### Configuration système

```bash
sudo useradd monitor
sudo cp sentinel.service /etc/systemd/system/
sudo systemctl enable sentinel
sudo systemctl start sentinel
```

### Gestion des services

- Utilisation de systemd pour daemoniser le service
- Surveillance des processus critiques (sshd, apache, etc.)
- Redémarrage automatique en cas de panne

### Réseau

Ports surveillés : 22 (SSH), 80 (HTTP), 443 (HTTPS)

Tests réseau :

```bash
nc -zv localhost 22
curl http://localhost
ss -tlnp | grep :80
```

Configuration réseau avancée :

- Vérification des interfaces (`ip addr`)
- Routage et firewall (`iptables`, `ufw`)
- Monitoring des connexions (`netstat`, `ss`)

### Sécurité

Firewall :

```bash
iptables -A INPUT -p tcp --dport 22 -j ACCEPT
iptables -A INPUT -p tcp --dport 80 -j ACCEPT
iptables -A INPUT -p tcp --dport 443 -j ACCEPT
iptables -P INPUT DROP
```

Fail2ban :

```bash
sudo apt install fail2ban
sudo systemctl enable fail2ban
sudo systemctl start fail2ban
```

Détection d'intrusions :

- Analyse des logs pour tentatives de brute force
- Surveillance des accès non autorisés
- Alertes sur anomalies réseau

---

## Installation

```bash
git clone <repo>
cd sentinel-monitor
pip install -r requirements.txt
```

---

## Utilisation

```bash
python agent/monitor.py
```

---

## Features

- Monitoring CPU / RAM
- Analyse logs
- Scan services
- Alerting

---

## Bonus

- Dashboard Flask
- Export Prometheus
- Alert Slack / Discord
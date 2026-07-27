# Firewall Rules

## Open Ports
- 22/tcp - SSH
- 6443/tcp - Kubernetes API
- 80/tcp - HTTP
- 443/tcp - HTTPS
- 5000/tcp - Local Registry

## Commands

sudo ufw allow 22/tcp
sudo ufw allow 6443/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow 5000/tcp
sudo ufw enable

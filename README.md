# Final Project - DevOps

## Project Overview
A production-grade Flask application deployed on Kubernetes (k3s) with full observability stack.

## Repository
- **GitHub:** https://github.com/yourusername/final-project
- **Branch Strategy:** GitFlow

## Quick Start

# 1. Clone the repository
git clone https://github.com/yourusername/final-project.git
cd final-project

# 2. Deploy with Helm
helm upgrade --install myapp ./09_kubernetes/helm/myapp --namespace myapp --create-namespace

# 3. Get NodePort
kubectl get svc -n myapp

# 4. Test
curl http://<NODE_IP>:<NODE_PORT>/health
Branch Strategy
main: Production-ready code

develop: Development branch

feature/*: New features

hotfix/*: Emergency fixes

release/*: Release preparation

Merge Request Process
Create feature branch from development

Make changes and commit

Push and create MR to develop

Code review required

Merge after approval

Structure

├── 01_linux_infra/ - VM and network configuration
├── 02_network_security/ - Firewall rules
├── 03_bash_automation/ - Health check scripts
├── 04_application/ - Flask application and Dockerfile
├── 05_reverse_proxy/ - Ingress configuration
├── 06_ansible/ - Ansible playbooks
├── 07_git_workflow/ - Git workflow documentation
├── 08_observability/ - Prometheus + Grafana
├── 09_kubernetes/ - Helm charts
├── 10_cicd_gitops/ - CI/CD pipeline
└── 11_documentation/ - Architecture and lessons learned
Access
Grafana: http://130.185.123.1:30279 (admin/admin123)

Applications: http://130.185.123.1:30792/health

Technologies
Kubernetes (k3s)

Docker
Helm
Ansible
Prometheus + Grafana
GitLab CI
Traefik Ingress


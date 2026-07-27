# Architecture Diagram
# Architecture Diagram
┌─────────────────────────────────────────────────────────────────┐
│ Users / Internet │
└─────────────────────────────────────────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────────────┐
│ Traefik Ingress │
│ (Ingress Controller) │
└─────────────────────────────────────────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────────────┐
│ Flask Application │
│ (Deployment: 2 replicas) │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ - /health (Health check) │ │
│ │ - /api/tasks (CRUD operations) │ │
│ └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
│
▼
┌─────────────────────────────────────────────────────────────────┐
│ PostgreSQL (Optional) │
│ (StatefulSet) │
└─────────────────────────────────────────────────────────────────┘
## Infrastructure

| Component | Details |
|-----------|---------|
| **Master** | k8s-master (130.185.123.1) |
| **Worker 1** | k8s-worker1 (130.185.122.115) |
| **Worker 2** | k8s-worker2 (185.204.168.178) |
| **Kubernetes** | k3s v1.36.2 |
| **Container Registry** | Local (localhost:5000) |
| **Ingress** | Traefik |
| **Monitoring** | Prometheus + Grafana |

## Data Flow

1. User sends request to `http://<NODE_IP>:<NODE_PORT>/health`
2. Traefik Ingress routes to Flask Service
3. Flask Service forwards to Flask Pod
4. Flask Pod returns JSON response
5. Prometheus collects metrics from pods
6. Grafana visualizes metrics and triggers alerts

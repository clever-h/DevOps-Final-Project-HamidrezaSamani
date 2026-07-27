# Observability Stack

## Components
- **Prometheus**: Metrics collection
- **Grafana**: Visualization
- **AlertManager**: Alert management
- **kube-state-metrics**: Kubernetes metrics

## Access Grafana
```bash
kubectl port-forward -n monitoring svc/prometheus-grafana 3000:80
# http://localhost:3000
# Username: admin
# Password: admin123
Alerts
MyAppPodDown: Triggered when myapp has 0 replicas

MyAppHighCPU: Triggered when CPU > 50% for 2 minutes

Test Alerts
bash
# Scale down to 0
kubectl scale deployment myapp --replicas=0 -n myapp
# Wait 1 minute
# Check alerts
kubectl get alerts -n monitoring
# Scale back up
kubectl scale deployment myapp --replicas=2 -n myapp
Files
alerts.yaml: Alert rules

runbook.md: Troubleshooting guide

monitoring-pods-final.txt: Pod status

prometheus-rules-final.txt: Prometheus rules

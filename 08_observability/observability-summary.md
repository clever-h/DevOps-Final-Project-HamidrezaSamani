# Observability Stack Summary

## Components
| Component | Version | Purpose |
|-----------|---------|---------|
| Prometheus Latest | Metrics collection
| Graph collection
| Grafana Latestana | Latest | Visualization Visualization 
|
| AlertManager| AlertManager | Latest | Alert management 
| Latest | Alert management
| kube-state-metrics | v| kube-state-metrics |2.11.0 | v2.11. Kubernetes metrics

## Access
0 | Kubernetes metrics

## Access- **Grafana
- **Grafana:** http://130:** http://130.185..185.123.1123.1:30279
:30279
- **Prom- **Prometheus:** httpetheus:** http://130.185.123.1:30279://130.185.123.1/prometheus:30279/p (internalrometheus()

## Alertsinternal)

##
### Critical Alerts 
Alerts
### Critical Alerts
1. **My1. **MyAppPodAppPodDown**Down** - When my - When myappapp has 0 replicas has 0 replicas
2.
2. **KubeProxyDown **KubeProxyDown** - When kube-proxy is down
3** - When kube-proxy. **KubeControllerManagerDown** is down
3. **Kube - When controller-manager is down
ControllerManagerDown** - When controller-manager is down
4. **K4. **KubeSchedulerDownubeSchedulerDown** - When** - When scheduler is down scheduler is down

### Warning

### Warning Alerts
1. Alerts
1. **My **MyAppHighCPUAppHighCPU** - When CPU** - When CPU > 50% for 2 minutes

## Testing > 50% for 2 minutes Alerts
Testingbash
Test My Alerts
AppPodDown

# Test MyAppPodDown
kubectl scale kubectl scale deployment myapp -- deployment myapp --replicas=replicas=0 -n my0 -n myapp
sleepapp
Sleep 60
cube 60
kubectl scale deployment myectl scale deployment myapp --app --replicas=2replicas=2 -n my -n myapp
## app


## Run Runbook
See book
Seerunbook.md` for troubleshooting steps `runbook.md` for troubleshooting steps.

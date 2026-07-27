# Grafana Dashboard Information

## Access
- **URL:** http://130.185.123.1:30279
- **Username:** admin
- **Password:** admin123

## Active Alerts
The following alerts are currently active in the cluster:

### 1. Watchdog
- **Alert Name:** Watchdog
- **State:** firing
- **Severity:** none
- **Description:** Watchdog alert that ensures Alertmanager is working

### 2. KubeProxyDown
- **Alert Name:** KubeProxyDown
- **State:** firing
- **Severity:** critical
- **Description:** Kube-proxy is down on the cluster

### 3. KubeControllerManagerDown
- **Alert Name:** KubeControllerManagerDown
- **State:** firing
- **Severity:** critical
- **Description:** Kube-controller-manager is down

### 4. KubeSchedulerDown
- **Alert Name:** KubeSchedulerDown
- **State:** firing
- **Severity:** critical
- **Description:** Kube-scheduler is down on the cluster

## Custom Alerts
My custom alerts defined in `alert-rule.yaml`:

### MyAppPodDown
- **Condition:** Deployment has 0 available replicas for 1 minute
- **Severity:** critical
- **Action:** Check pod status and restart deployment

### MyAppHighCPU
- **Condition:** Pod CPU usage > 50% for 2 minutes
- **Severity:** warning
- **Action:** Scale up deployment or investigate application logs

## Dashboard ID
- Prometheus datasource: Prometheus
- Explore URL: `http://130.185.123.1:30279/explore`

# Alert Test Results

## Test: MyAppPodDown
- **Date:** $(date)
- **Action:** Scaled my app deployment to 0 replicas
- **Result:** Alert "MyAppPodDown" changed to "firing" state after 1 minute
- **Resolution:** Scaled deployment back to 2 replicas
- **Status:** Alert returned to normal state

## Screenshot
Grafana screenshot showing the alert in firing state is available at:
`http://130.185.123.1:30279`

## Commands Used

# Trigger alert
kubectl scale deployment myapp --replicas=0 -n myapp

# Check alert
kubectl get prometheusrules -n monitoring
curl -s http://localhost:9090/api/v1/alerts | jq '.data.alerts[] | select(.labels.alertname=="MyAppPodDown")'

# Resolve alert
kubectl scale deployment myapp --replicas=2 -n myapp

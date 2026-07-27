# Runbook for Alerts

## Alert: PodDown
**Symptom:** myapp pod is not running
**Resolution:**
1. Check pod status: `kubectl get pods -n myapp'
2. Describe the pod: `kubectl describe pod <pod-name> -n myapp`
3. Check logs: `kubectl logs <pod-name> -n myapp`

## Alert: HighCPUUsage
**Symptom:** CPU usage above 80%
**Resolution:**
1. Check current usage: `kubectl top pods -n myapp`
2. Scale up: `kubectl scale deployment myapp --replicas=3 -n myapp`
3. Review application logs

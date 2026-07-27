# Observability Setup

## Prometheus + Grafana Installation

helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install prometheus prometheus-community/kube-prometheus-stack \ 
--namespace monitoring --create-namespace
Access Grafana

kubectl port-forward -n monitoring svc/prometheus-grafana 3000:80

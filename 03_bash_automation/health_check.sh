#!/bin/bash
echo "====================================="
echo "     Health Check Report"
echo "====================================="

echo -e "\n[1] Cluster Nodes:"
kubectl get nodes

echo -e "\n[2] Pods in myapp namespace:"
kubectl get pods -n myapp

echo -e "\n[3] Services in myapp namespace:"
kubectl get svc -n myapp

echo -e "\n[4] Testing /health endpoint:"
NODE_PORT=$(kubectl get svc -n myapp -o jsonpath='{.items[0].spec.ports[0].nodePort}')
echo "NodePort: $NODE_PORT"

echo -e "\n--- Master (130.185.123.1) ---"
curl -s http://130.185.123.1:${NODE_PORT}/health

echo -e "\n--- Worker1 (130.185.122.115) ---"
curl -s http://130.185.122.115:${NODE_PORT}/health

echo -e "\n--- Worker2 (185.204.168.178) ---"
curl -s http://185.204.168.178:${NODE_PORT}/health

echo -e "\n\n====================================="
echo "     Health Check Completed"
echo "====================================="

# Kubernetes Cluster Setup

## Installation

curl -sfL https://get.k3s.io | sh-
Nodes Status

NAME STATUS ROLES AGE VERSION
k8s-master Ready control-plane 66m v1.36.2+k3s1
k8s-worker1 Ready worker 59m v1.36.2+k3s1
k8s-worker2 Ready worker 58m v1.36.2+k3s1
Namespace

kubectl create namespace myapp
Application Status

kubectl get pods -n myapp

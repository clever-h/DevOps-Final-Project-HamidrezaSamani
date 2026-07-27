# Server Information

## Master Node
- Name: k8s-master
- Public IP: 130.185.123.1
- Private IP: 130.185.123.1
- Role: control-plane
- OS: Ubuntu 22.04.5 LTS

## Worker Node 1
- Name: k8s-worker1
- Public IP: 130.185.122.115
- Private IP: 130.185.122.115
- Role: worker
- OS: Ubuntu 22.04.5 LTS

## Worker Node 2
- Name: k8s-worker2
- Public IP: 185.204.168.178
- Private IP: 185.204.168.178
- Role: worker
- OS: Ubuntu 22.04.5 LTS

## Cluster Status
```bash
$ kubectl get nodes
NAME          STATUS   ROLES           AGE   VERSION
k8s-master    Ready    control-plane   25m   v1.36.2+k3s1
k8s-worker1   Ready    worker          18m   v1.36.2+k3s1
k8s-worker2   Ready    worker          17m   v1.36.2+k3s1

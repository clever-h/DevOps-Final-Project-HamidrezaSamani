# Ansible Configuration

## Inventory
- 1 Master node (k8s-master)
- 2 Worker nodes (k8s-worker1, k8s-worker2)

## Playbooks
- `site.yml`: Main playbook for cluster setup

## Usage

ansible-playbook -i inventory.ini site.yml

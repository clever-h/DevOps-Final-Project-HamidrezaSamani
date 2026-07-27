# Troubleshooting Documentation

## Problem 1: 403 Forbidden on registry.k8s.io
**Symptom:** `failed to resolve image: unexpected status from HEAD request to https://registry.k8s.io/v2/pause/manifests/3.9: 403 Forbidden`
**Root Cause:** IP range blocked by Google's container registry due to sanctions.
**Solution:** Used k3s instead of kubeadm.

## Problem 2: Deprecated apt-key
**Symptom:** `Warning: apt-key is deprecated. gpg: no valid OpenPGP data found.`
**Root Cause:** The old method of adding Kubernetes repositories is deprecated.
**Solution:** Used new method with direct GPG key download:

curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.28/deb/Release.key | sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo "deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.28/deb/ /" | sudo tee /etc/apt/sources.list.d/kubernetes.list

Problem 3: DNS Resolution Failure
Symptom: Temporary failure in name resolution
Root Cause: DNS servers not configured properly.
Solution: Set /etc/resolv.conf with Cloudflare DNS:


sudo tee /etc/resolv.conf > /dev/null << 'EOF'
nameserver 1.1.1.1
nameserver 8.8.8.8

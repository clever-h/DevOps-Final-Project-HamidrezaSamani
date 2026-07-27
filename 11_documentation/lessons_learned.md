# Lessons Learned

## Challenges I faced

### 1. 403 Error Downloading Kubernetes Images
**Problem:** When I tried to install a cluster with kubeadm, I was getting `403 Forbidden` error from registry.k8s.io.
**Solution:** I used k3s instead of kubeadm because it doesn't require downloading images from registry.k8s.io.

### 2. apt-key Deprecated Error
**Problem:** The `apt-key` command was no longer supported.
**Solution:** I used the new method with `gpg --dearmor`.

### 3. DNS Error
**Problem:** The server could not resolve external addresses.
**Solution:** I configured the `/etc/resolv.conf` file with servers 1.1.1.1 and 8.8.8.8.

### 4. ImagePullBackOff on Workers
**Problem:** Workers could not pull the image from the local registry.
**Solution:** I manually pulled the image onto each Worker and configured registries.yaml.

### 5. HTTPS error for local registry
**Problem:** containerd wanted to connect to the registry with HTTPS but the registry was HTTP.
**Solution:** I added the `insecure_skip_verify: true` option in registries.yaml.

### 6. Grafana error
**Problem:** Port 3000 was busy or Grafana was not starting.
**Solution:** I changed the port or killed the previous process.

## Things I learned

1. **k3s** is a great alternative to kubeadm in limited environments.
2. **Local Registry** is very useful for working in offline environments.
3. **Helm** makes deploying very easy.
4. **Observability** (Prometheus + Grafana) is essential for monitoring.
5. **Ansible** is great for automating repetitive tasks.
6. **GitLab CI** is a complete and free CI/CD.

## Tools I used

- **Kubernetes (k3s)**: Cluster management
- **Docker**: Image building
- **Helm**: Deploy management
- **Ansible**: Automation
- **Prometheus + Grafana**: Monitoring
- **GitLab CI**: CI/CD
- **Traefik**: Ingress Controller

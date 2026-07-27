
Deployment Guide
Prerequisites
3 Ubuntu 22.04 VMs

SSH access

Step 1: Setup DNS

sudo tee /etc/resolv.conf > /dev/null << 'EOF'
nameserver 1.1.1.1
nameserver 8.8.8.8

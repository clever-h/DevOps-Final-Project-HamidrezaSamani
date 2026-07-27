#!/bin/bash
mkdir -p audit_output
HOSTNAME=$(hostname)
OUTPUT="audit_output/server_audit_${HOSTNAME}.txt"

echo "=== Server Audit: $HOSTNAME ===" > $OUTPUT
echo "Date: $(date)" >> $OUTPUT
echo "----------------------------------------" >> $OUTPUT

echo -e "\n--- System Info ---" >> $OUTPUT
uname -a >> $OUTPUT

echo -e "\n--- CPU Info ---" >> $OUTPUT
lscpu >> $OUTPUT

echo -e "\n--- Memory ---" >> $OUTPUT
free -h >> $OUTPUT

echo -e "\n--- Disk ---" >> $OUTPUT
df -h >> $OUTPUT

echo -e "\n--- Network ---" >> $OUTPUT
ip addr show >> $OUTPUT

echo -e "\n--- Running Services ---" >> $OUTPUT
systemctl list-units --type=service --state=running >> $OUTPUT

echo "Audit saved to $OUTPUT"

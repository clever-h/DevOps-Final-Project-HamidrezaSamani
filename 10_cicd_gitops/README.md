# CI/CD Pipeline

## GitLab CI Stages
1. **Lint**: Code formatting check
2. **Build**: Docker image build and push
3. **Test**: Run unit tests
4. **Deploy**: Update Helm chart and deploy to Kubernetes

## Trigger
Pipeline runs on every push to the `main` branch.

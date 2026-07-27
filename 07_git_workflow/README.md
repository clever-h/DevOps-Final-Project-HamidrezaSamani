# Git Workflow

## Repository Setup
- **Remote:** https://github.com/yourusername/final-project
- **Default Branch:** main

## Branching Strategy (GitFlow)

### Main Branches
| branch Purpose | Protection Rules
|--------|---------|------------------|
| ``main'' | Production-ready code Requires MR, CI passing
| ``develop'' | Integration branch | Requires MR, CI passing

### Supporting Branches
| Branch Type | Naming | Purpose | Base Branch |
|-------------|--------|---------|-------------|
| Features | `feature/*` | New features ``develop'' |
| Hotfix | `hotfix/*` | Emergency fixes ``main'' |
| release | `release/*` | Release preparation ``develop'' |

## Workflow Example

### Creating a New Feature

# 1. Create feature branch
git checkout develop
git pull origin develop
git checkout -b feature/add-health-endpoint

# 2. Make changes
# Edit files, add new code

# 3. Stage and commit
git add.
git commit -m "feat: add health endpoint"

# 4. Push to remote
git push origin feature/add-health-endpoint

# 5. Create Merge Request
# Open GitHub/GitLab and create MR to develop
Creating a Hotfix

# 1. Create hotfix branch from main
git checkout main
git pull origin main
git checkout -b hotfix/fix-cpu-issue

# 2. Fix the issue and commit
git add.
git commit -m "fix: resolve high CPU usage"

# 3. Push and create MR to main
git push origin hotfix/fix-cpu-issue
Commit Message Convention

<type>(<scope>): <subject>

<type>:
- feat: New feature
- fix: Bug fix
- docs: Documentation
- style: Code style
- refactor: Code refactoring
- test: Tests
- chore: Maintenance

<scope>:
- app: Application code
- Infra: Infrastructure
- helm: Helm charts
- Monitoring: Observability

Example:
feat(app): add /health endpoint for monitoring
fix(infra): correct k3s registries.yaml configuration
docs(monitoring): add alert runbook
Merge Request Checklist
□ Code passes CI/CD pipeline
□ Tests are passing
□ Documentation is updated
□ At least one reviewer approved
□ No conflicts with target branch
□ Commit messages follow convention
Protected Branches
Branch Rule
main no direct push, requires MR
develop No direct push, requires MR
CI/CD Pipeline Triggers
Action Trigger
Push to develop Build and test
Push to main Build, test, and deploy
MR to main Build and test (blocked until passing)
MR to develop Build and test (blocked until passing)

# Cats vs Dogs CI/CD

Pipeline file: .github/workflows/ci-cd.yml

Stages: Build, Test, Publish image (GitHub Container Registry), Deploy to Kubernetes (kind cluster created inside the pipeline), then a check that the app responds.

Trigger: every push to the main branch.

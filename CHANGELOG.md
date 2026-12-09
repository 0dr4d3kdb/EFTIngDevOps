# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [Unreleased]

### Added
- Base de microservicios FastAPI `catalog` y `orders` (reutilizada de EP2).
- Pipeline CI/CD en GitHub Actions con pruebas, cobertura 80%, SonarCloud, Snyk, Gitleaks y Trivy.
- Publicación de imágenes en Docker Hub (`catalog-service`, `orders-service`).
- Manifiestos Kubernetes para Amazon EKS (`cluster-lab.yaml`, deployments, services).
- Istio: Gateway, VirtualService y PeerAuthentication (mTLS).
- Observabilidad con Kiali + Prometheus y CloudWatch Container Insights.
- Prueba de aceptación (`scripts/smoke.sh`).
- Documentación de branching, contribución, evidencias y presentación.

## [1.0.0] - 2026-12-09

### Added
- Primera versión entregable de la Evaluación Final Transversal DOY0101.

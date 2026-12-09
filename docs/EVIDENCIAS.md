# Mapa de evidencias por indicador

Este documento cruza cada indicador de logro del EFT con la evidencia concreta en el repositorio.

## Encargo

| IE | Indicador | Evidencia | Dónde |
|---|---|---|---|
| IE1 | Estrategias de ramificación | Ramas `main`, `develop`, `feature/*`, `hotfix/*`; protección de `main` | repo + `docs/BRANCHING.md` |
| IE2 | Dockerfile para contenerizar | Dockerfiles multi-stage non-root de catalog y orders | `catalog/Dockerfile`, `orders/Dockerfile` |
| IE3 | Flujo con feature + hotfix y PRs | Ramas feature/hotfix + PRs + `git log --graph` | repo + `docs/BRANCHING.md` |
| IE4 | Automatización en GitHub Actions | Workflow CI/CD completo | `.github/workflows/ci-cd.yml` |
| IE5 | Documentación de branches | Propósito y uso de cada rama | `docs/BRANCHING.md`, `docs/CONTRIBUTING.md` |
| IE6 | Construcción de imagen Docker | Jobs de build de ambas imágenes | `ci-cd.yml` (`build-push`) |
| IE7 | Pruebas en contenedor + push Docker Hub | Job `tests-container` + push a Docker Hub | `Dockerfile.test`, `ci-cd.yml` |
| IE8 | SonarQube + Snyk + Dependabot | Job `sonar`, job `security`, `dependabot.yml` | `.github/` |
| IE9 | Trigger en develop/PR y corte por seguridad | `on.push.develop`, `on.pull_request.main`, Snyk/Trivy cortan | `ci-cd.yml` |
| IE10 | Despliegue continuo en Kubernetes | Deploy a EKS con `kubectl` | `cd.yml`, `k8s/` |
| IE12 | Istio + CloudWatch | Gateway/VirtualService/mTLS + addon y dashboard | `k8s/istio/`, `monitoring/` |
| IE13 | Pruebas de aceptación + políticas de seguridad | `smoke.sh` + environment `production` + CODEOWNERS | `scripts/`, `.github/` |

## Presentación

| IE | Evidencia |
|---|---|
| Explicación del pipeline | `.github/workflows/ci-cd.yml` + corridas en Actions |
| Demo de microservicios | `kubectl get pods,svc` + URL del LoadBalancer |
| Observabilidad | Capturas de Kiali (grafo/mTLS) y CloudWatch (CPU/memoria/logs) |
| Guion y defensa | `docs/PRESENTACION.md` |

## Capturas a adjuntar (carpeta `docs/evidencias/`)

Evidencia en texto ya capturada (ver `docs/evidencias/README.md`):

- [x] `01-pipeline-ci.txt` — corridas de GitHub Actions
- [x] `02-cobertura.txt` — pytest-cov sobre 80%
- [x] `03-kubernetes.txt` — pods 2/2, servicios, Istio y LoadBalancers
- [x] `04-aceptacion-smoke.txt` — smoke test contra el ingress
- [x] `05-cloudwatch.txt` — addon, log groups y dashboard
- [x] `06-git-log.txt` — historial de ramas

Capturas de pantalla complementarias:

- [ ] `01-github-actions-pipeline.png`
- [ ] `03-dockerhub-imagenes.png`
- [ ] `05-loadbalancer-http200.png`
- [ ] `06-kiali-grafo-mtls.png`
- [ ] `07-cloudwatch-cpu-memoria.png`

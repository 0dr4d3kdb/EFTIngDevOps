# Guion de presentación (EFT DOY0101)

Duración sugerida: 10–15 minutos + preguntas.

## 1. Apertura (1 min)
- Integrantes y objetivo: ciclo de vida DevOps de microservicios `catalog` y `orders`.
- Stack: Python/FastAPI, Docker, GitHub Actions, EKS, Istio, CloudWatch.

## 2. Repositorio y ramificación (2 min)
- Mostrar `main`, `develop`, `feature/*`, `hotfix/*`.
- `git log --oneline --graph --all`.
- PR de feature y de hotfix + protección de `main`.

## 3. CI/CD (3 min)
- `ci-cd.yml`: tests 80% → SonarCloud → Snyk → Gitleaks → build → Trivy → push Docker Hub.
- Corrida en verde en Actions y artefacto de cobertura.
- `cd.yml`: environment `production` → deploy a EKS → smoke test.

## 4. Contenedores y orquestación (2 min)
- Dockerfiles multi-stage non-root.
- `docker compose up -d --build --wait`.
- `kubectl -n microservices-demo get pods,svc` (2/2 sidecars) y URL del ELB.

## 5. Observabilidad (3 min)
- Kiali: grafo, mTLS, errores y latencias.
- CloudWatch: CPU/memoria y logs de contenedores.

## 6. Seguridad y cumplimiento (2 min)
- SonarCloud/Snyk/Dependabot, Trivy, Gitleaks.
- Branch protection + CODEOWNERS + environment con aprobación.
- Smoke test como prueba de aceptación.

## 7. Cierre (1 min)
- Desafíos y aprendizajes.
- Limpieza de costos del lab.

---

## Banco de preguntas

**¿Por qué Git Flow simplificado y no TBD puro?**
Permite separar feature/hotfix con PRs trazables sin la sobrecarga de release branches, manteniendo integración frecuente en `develop`.

**¿Cómo se asegura la trazabilidad?**
Commits convencionales, PRs con plantilla, tags (`v1.0.0`) y pipeline que asocia cada imagen al commit SHA.

**¿Qué pasa si una prueba falla?**
`pytest --cov-fail-under=80` corta el job; no se construye ni publica la imagen y el PR no puede mergear.

**¿Cómo se detiene un despliegue inseguro?**
Snyk (high) y Trivy (critical) cortan; el environment `production` exige aprobación manual.

**¿Qué aporta Istio frente a un Service normal?**
mTLS, métricas L7, control de rutas (VirtualService) y visualización en Kiali.

**¿Diferencia entre monitoreo y observabilidad?**
Monitoreo vigila métricas conocidas; observabilidad permite entender el estado interno con métricas, logs y trazas.

**¿Cómo se controlan los costos en AWS?**
`kubectl delete namespace`, `istioctl uninstall --purge` y `eksctl delete cluster`.

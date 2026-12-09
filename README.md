# EFT DOY0101 — Ingeniería DevOps

**Evaluación Final Transversal** — automatización del ciclo de vida de una aplicación de microservicios con prácticas DevOps.

Microservicios **Python / FastAPI**:
- **catalog** (`:8002`): consulta de productos.
- **orders** (`:8001`): gestión de pedidos (consume `catalog`).

## Arquitectura

```
Navegador / curl
      │
      ▼
 Istio Ingress Gateway (EKS)
      ├── /products ──► catalog (2 réplicas)
      └── /orders   ──► orders   (1 réplica, estado en memoria) ──► catalog
```

- **CI/CD**: GitHub Actions (tests, cobertura 80%, SonarCloud, Snyk, Gitleaks, Trivy, Docker Hub).
- **Contenedores**: imágenes multi-stage non-root publicadas en Docker Hub.
- **Orquestación**: Amazon EKS + Istio (mTLS) + Kiali.
- **Observabilidad**: CloudWatch Container Insights + Prometheus/Kiali.

## Estructura

```
EFTIngDevOps/
├── .github/                 # CI/CD, Dependabot, CODEOWNERS, plantilla PR
├── catalog/                 # microservicio de productos + Dockerfile
├── orders/                  # microservicio de pedidos + Dockerfile
├── tests/                   # pruebas pytest
├── k8s/                     # EKS (cluster-lab), deployments, services, Istio
├── monitoring/              # dashboard CloudWatch
├── scripts/                 # smoke test (prueba de aceptación)
├── docs/                    # branching, contribución, evidencias, presentación
├── compose.yaml             # app + healthchecks + límites
├── Dockerfile.test          # pruebas dentro de contenedor
└── requirements.txt
```

## Ejecución local

```bash
# Pruebas + cobertura
pip install -r requirements.txt pytest pytest-cov
python -m pytest tests/ -v --cov=catalog --cov=orders --cov-fail-under=80

# Pruebas dentro del contenedor
docker build -f Dockerfile.test -t eft-tests .
docker run --rm eft-tests

# App completa
docker compose up -d --build --wait
curl http://localhost:8002/products
curl "http://localhost:8001/orders?product_id=p1&quantity=2"
```

## Despliegue en EKS

```bash
aws sts get-caller-identity
eksctl create cluster -f k8s/cluster-lab.yaml
aws eks update-kubeconfig --name eft-cluster --region us-east-1

istioctl install --set profile=demo -y
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/catalog.yaml -n microservices-demo
kubectl apply -f k8s/orders.yaml  -n microservices-demo
kubectl apply -f k8s/istio/gateway.yaml
kubectl apply -f k8s/istio/virtualservice.yaml
kubectl apply -f k8s/istio/peer-authentication.yaml
kubectl apply -f k8s/kiali-lb.yaml

kubectl -n microservices-demo get pods,svc
```

> Reemplaza el ARN de `k8s/cluster-lab.yaml` si tu cuenta de laboratorio cambia.

## Documentación

- [`docs/BRANCHING.md`](docs/BRANCHING.md) — modelos de ramificación y flujo (IE1/IE3/IE5)
- [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) — commits, PRs y calidad
- [`docs/SEGURIDAD.md`](docs/SEGURIDAD.md) — herramientas, políticas y aceptación de riesgo
- [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md) — fallos encontrados y soluciones
- [`docs/DESPLIEGUE.md`](docs/DESPLIEGUE.md) — entorno desplegado, URLs y reconexión
- [`docs/EVIDENCIAS.md`](docs/EVIDENCIAS.md) — mapa de evidencias por indicador
- [`docs/PRESENTACION.md`](docs/PRESENTACION.md) — guion y banco de preguntas

## Secrets del repositorio

Configurar en **Settings → Secrets and variables → Actions**.

Secretos:

| Secreto | Valor |
|---|---|
| `DOCKERHUB_USER` | `0dr4d3kdb` |
| `DOCKERHUB_TOKEN` | token de acceso de Docker Hub (Read/Write) |
| `SONAR_TOKEN` | token de SonarCloud (My Account → Security) |
| `SNYK_TOKEN` | token de Snyk (Account settings → Auth Token) |
| `AWS_ACCESS_KEY_ID` | credencial temporal del Learner Lab (opcional, solo para CD) |
| `AWS_SECRET_ACCESS_KEY` | credencial temporal del Learner Lab (opcional) |
| `AWS_SESSION_TOKEN` | token de sesión del Learner Lab (opcional) |

Variables:

| Variable | Valor |
|---|---|
| `AWS_REGION` | `us-east-1` |
| `EKS_CLUSTER_NAME` | `eft-cluster` |
| `APP_URL` | URL del ingress: `http://<elb-del-ingress>` (sin barra final) |

> El workflow de CD se ejecuta en runners de GitHub, por lo que **no ve las
> credenciales locales de PowerShell**. Para desplegar desde Actions hay que
> cargar las credenciales temporales del Learner Lab como secretos. Si se
> prefiere desplegar en local, el workflow queda documentado pero no se lanza.
> Las credenciales del laboratorio expiran (~3–4 h): hay que refrescarlas antes
> de cada ejecución del CD.


# EFT DOY0101 - Ingenieria DevOps

Entrega final transversal. Tomamos los microservicios de EP2 (`catalog` y `orders`, Python/FastAPI) y les aplicamos el flujo DevOps trabajado en el semestre: control de versiones, CI/CD, seguridad, despliegue en EKS con Istio y monitoreo en CloudWatch.

## Que incluye

- **catalog** (`:8002`): productos y stock.
- **orders** (`:8001`): crea y lista pedidos consultando a `catalog`.
- **CI/CD** (GitHub Actions): pruebas, cobertura minima 80%, build, escaneos y despliegue a EKS.
- **Contenedores**: Dockerfiles multi-stage, usuario no root (`10001`).
- **Kubernetes**: EKS + Istio (mTLS) + Kiali, con HPA/PDB.
- **Observabilidad**: CloudWatch Container Insights + Prometheus/Kiali.

## Arquitectura

```text
Navegador / curl
      |
      v
Istio Ingress Gateway (EKS)
      +--> /products, /stock  --> catalog (2 replicas)
      +--> /orders            --> orders  (1 replica, estado en memoria) --> catalog
```

`orders` queda en 1 replica porque guarda los pedidos en memoria (con mas replicas cada pod mostraria una lista distinta). `catalog` corre con 2 replicas y HPA.

## Estructura del repo

```text
.
|-- .github/         # workflows CI/CD, Dependabot, CODEOWNERS, plantilla PR
|-- catalog/         # API de productos + Dockerfile
|-- orders/          # API de pedidos + Dockerfile
|-- tests/           # pruebas pytest (unitarias e integracion)
|-- k8s/             # manifests EKS, Istio, HPA/PDB
|-- monitoring/      # dashboard CloudWatch
|-- scripts/         # smoke test y scripts de evidencia/alarma
|-- docs/evidencias/ # evidencias de ejecucion
|-- compose.yaml
|-- Dockerfile.test
`-- requirements.txt
```

## Ejecucion local

Requisitos: Python 3.13+ y Docker Desktop.

```bash
python -m pip install -r requirements.txt
python -m pip install pytest pytest-cov
python -m pytest tests/ -v --cov=. --cov-report=term-missing --cov-fail-under=80

docker build -f Dockerfile.test -t eft-tests .
docker run --rm eft-tests

docker compose up -d --build --wait
curl http://localhost:8002/products
curl -X POST "http://localhost:8001/orders?product_id=p1&quantity=2"
curl http://localhost:8001/orders

# Smoke (igual que en CI)
CATALOG_BASE=http://localhost:8002 ORDERS_BASE=http://localhost:8001 bash scripts/smoke.sh
docker compose down -v
```

## CI/CD

- **CI** (`.github/workflows/ci-cd.yml`, push/PR a `develop` y `main`): tests + cobertura (>=80%), pruebas en contenedor, aceptacion pre-deploy (`docker compose` + smoke), Snyk (dependencias, high), Gitleaks (secretos), SonarCloud (Quality Gate), build + Trivy (CRITICAL) y push a Docker Hub.
- **CD** (`.github/workflows/cd.yml`): se dispara cuando CI termina OK en `main` (o manual). Despliega a EKS con aprobacion del environment `production` y luego corre smoke test contra el ingress.
- Las imagenes se publican en Docker Hub (`0dr4d3kdb/*`) porque el lab no usa ECR.

## Despliegue y operacion (EKS / Learner Lab)

| Dato | Valor |
|---|---|
| Cuenta / region | `590183680860` / `us-east-1` |
| Cluster | `eft-cluster` (EKS 1.32, 2 nodos `t3.medium`) |
| Namespace | `microservices-demo` |
| Repo | https://github.com/0dr4d3kdb/EFTIngDevOps |

URLs (verificadas 2026-12-09; cambian si se recrea el ELB):
- App: `http://a0ac5f9b11af54b79b2582e55ca2147f-1493963550.us-east-1.elb.amazonaws.com`
- Kiali: `http://a3185ed53bc36400baf072025f522f20-1607861123.us-east-1.elb.amazonaws.com:20001/kiali/`

Reconectar (credenciales temporales del lab, expiran aprox. cada 3-4 h):
```bash
aws configure
aws sts get-caller-identity
aws eks update-kubeconfig --name eft-cluster --region us-east-1
kubectl get nodes
kubectl -n microservices-demo get pods
bash scripts/smoke.sh http://<elb-del-ingress>
```

Recrear desde cero:
```bash
eksctl create cluster -f k8s/cluster-lab.yaml
aws eks update-kubeconfig --name eft-cluster --region us-east-1
istioctl install --set profile=demo -y
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/catalog.yaml -f k8s/orders.yaml
kubectl apply -f k8s/istio/gateway.yaml -f k8s/istio/virtualservice.yaml -f k8s/istio/peer-authentication.yaml
kubectl apply -f k8s/catalog-hpa.yaml -f k8s/pdb.yaml -f k8s/kiali-lb.yaml
kubectl apply -f https://raw.githubusercontent.com/istio/istio/release-1.32/samples/addons/prometheus.yaml
kubectl apply -f https://raw.githubusercontent.com/istio/istio/release-1.32/samples/addons/kiali.yaml
aws eks create-addon --cluster-name eft-cluster --region us-east-1 --addon-name amazon-cloudwatch-observability
aws cloudwatch put-dashboard --region us-east-1 --dashboard-name eft-cluster --dashboard-body file://monitoring/cloudwatch-dashboard.json
EMAIL=tu-correo@dominio.cl bash scripts/crear-alarma.sh
```

Para bajar costos al terminar:
```bash
kubectl delete namespace microservices-demo
istioctl uninstall --purge -y
eksctl delete cluster --name eft-cluster --region us-east-1
```

## Seguridad

- **Scans en CI**: Gitleaks (secretos), Snyk (deps, high), Trivy (CRITICAL en imagen), SonarCloud (Quality Gate). Dependabot abre PRs de actualizacion.
- **Contenedores**: multi-stage, `USER 10001`, `runAsNonRoot`, `cap_drop: ALL`, `no-new-privileges`.
- **Cluster**: mTLS `STRICT` con Istio, despliegue con aprobacion manual (`production`), secretos en GitHub Secrets/Variables.
- **Excepcion documentada**: `SNYK-PYTHON-HTTPX-23352778` (httpx, sin fix publicado). Se acepta temporalmente en `.snyk` hasta 2027-03-31; el uso es solo interno `orders -> catalog` dentro del cluster.

## Problemas comunes

- **SonarCloud falla (Automatic Analysis activo)**: en SonarCloud > Administration > Analysis Method desactivar Automatic Analysis.
- **Pods en `CreateContainerConfigError` (runAsNonRoot)**: la imagen debe usar UID numerico (aca `10001`).
- **`GET /orders` devuelve listas distintas**: pasa si orders escala a mas de 1 replica (estado en memoria). Se mantiene en 1.
- **Nodos no aparecen / pods Pending tras reanudar el lab**: `kubelet` quedo apuntando a Docker en vez de containerd; revisar por SSM, corregir la unit de kubelet y ejecutar `systemctl daemon-reload && systemctl enable --now kubelet`.

## Branching y trazabilidad

Se uso un GitFlow simplificado: `main` estable, `develop` para integracion, y ramas cortas `feature/*` y `hotfix/*` que entran por PR. Ejemplos reales en el historial: PR #6/#8 (hotfix) y PR #7 (feature/stock), ademas de PR #9 con evidencias. Commits con Conventional Commits (`feat/fix/docs/ci/test/chore`). La proteccion se apoyo en PR + checks de CI y aprobacion del environment `production` para CD.

## Evidencias

Las evidencias estan en [`docs/evidencias/`](docs/evidencias/) (capturas + salidas + metricas).

- **Ramas/PRs (IE1,IE3,IE5)**: PRs #6, #7, #8, #9 mergeados; `docs/evidencias/06-git-log.txt`, `02-ramas-prs-github.png`.
- **CI/CD y calidad (IE4,IE7,IE8,IE9)**: `01-pipeline-ci.txt`, `02-cobertura.txt`, `18-sonar-quality-gate.png`, `19-actions-ci-verde.png`.
- **Imagenes Docker (IE2,IE6)**: Dockerfiles del repo y `14-dockerhub.png`.
- **K8s/Istio/aceptacion (IE10,IE12,IE13)**: `03-kubernetes.txt`, `04-aceptacion-smoke.txt`, `11-kiali-grafo.png`, `13-app-elb.png`, `07-istio-metricas.txt`.
- **CloudWatch (IE11,IE12)**: `05-cloudwatch.txt`, `15-cloudwatch-cpu-memoria.png`.

Resultados medidos (2026-12-09): smoke OK (200 y 4xx esperado), 27.23 req/s sin 5xx, latencia p95 `catalog` 4.86 ms / `orders` 75.21 ms, nodos con CPU ~5% y alarma `eft-cluster-cpu-alta` en OK.

## Uso de IA

Se uso OpenCode (GPT-5.4 mini) como apoyo para diagnostico, scripts de evidencia y borradores de docs/manifests; los cambios se revisaron y ejecutaron en el entorno real (EKS/CloudWatch/GitHub). Las reflexiones personales deben quedar escritas por cada integrante:

- **Daniel Betancourt:** *Mi participación en el proyecto estuvo enfocada principalmente en la configuración del pipeline CI/CD, el despliegue en AWS y la supervisión del funcionamiento de la aplicación. Una de las dificultades que enfrenté fue recuperar el clúster eft-cluster después de reanudar el laboratorio, ya que los nodos no lograban conectarse correctamente. Esta experiencia me permitió entender que no basta con que las pruebas y el pipeline funcionen, sino que también es fundamental comprobar que todo opere correctamente en el entorno real. Para un próximo proyecto, mejoraría la automatización de las pruebas y la preparación del entorno para evitar problemas durante los despliegues.*

- **Rodrigo Muñoz:** *Mi participación estuvo enfocada principalmente en el desarrollo de los microservicios catalog y orders, además de sus pruebas e integración con el pipeline. Uno de los desafíos fue resolver las limitaciones del servicio de pedidos, que almacena la información en memoria y requiere mantenerse con una sola réplica. Durante el proyecto aprendí la importancia de integrar las pruebas y la seguridad desde el inicio del desarrollo, y no dejarlas solamente para el final. Si tuviera que repetir la experiencia, incorporaría una base de datos para los pedidos y planificaría mejor las distintas etapas de trabajo.*

## Secrets / variables (GitHub Actions)

Configurar en Settings > Secrets and variables > Actions: `DOCKERHUB_USER`, `DOCKERHUB_TOKEN`, `SONAR_TOKEN`, `SNYK_TOKEN`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN` y variables `AWS_REGION=us-east-1`, `EKS_CLUSTER_NAME=eft-cluster`, `APP_URL=<ingress>`.

# Despliegue y continuidad

Estado del despliegue y cómo retomarlo desde otro equipo.

## Datos del entorno

| Dato | Valor |
|---|---|
| Repositorio | https://github.com/0dr4d3kdb/EFTIngDevOps (público) |
| Cuenta AWS | `590183680860` (Learner Lab) |
| Región | `us-east-1` |
| Clúster EKS | `eft-cluster` (2 nodos `t3.medium`) |
| Namespace | `microservices-demo` |
| Istio | perfil `demo`, mTLS `STRICT` |
| Imágenes | `0dr4d3kdb/catalog-service`, `0dr4d3kdb/orders-service` (Docker Hub público) |

## URLs

| Recurso | URL |
|---|---|
| App (ingress) | http://a0ac5f9b11af54b79b2582e55ca2147f-1493963550.us-east-1.elb.amazonaws.com |
| Kiali | http://a3185ed53bc36400baf072025f522f20-1607861123.us-east-1.elb.amazonaws.com:20001/kiali/ |

> Los hostnames del ELB cambian si se elimina y recrea el clúster.

## Retomar desde otro equipo

1. Refrescar credenciales del Learner Lab (AWS Details → Show) y configurarlas:
   ```bash
   aws configure
   aws sts get-caller-identity
   ```
2. Reconectar `kubectl` al clúster:
   ```bash
   aws eks update-kubeconfig --name eft-cluster --region us-east-1
   kubectl get nodes
   kubectl -n microservices-demo get pods
   ```
3. Prueba de aceptación:
   ```bash
   bash scripts/smoke.sh http://<elb-del-ingress>
   ```

## Recrear el clúster desde cero (si el lab lo eliminó)

```bash
eksctl create cluster -f k8s/cluster-lab.yaml
aws eks update-kubeconfig --name eft-cluster --region us-east-1

istioctl install --set profile=demo -y
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/catalog.yaml
kubectl apply -f k8s/orders.yaml
kubectl apply -f k8s/istio/gateway.yaml
kubectl apply -f k8s/istio/virtualservice.yaml
kubectl apply -f k8s/istio/peer-authentication.yaml
kubectl apply -f k8s/kiali-lb.yaml

kubectl apply -f https://raw.githubusercontent.com/istio/istio/release-1.32/samples/addons/prometheus.yaml
kubectl apply -f https://raw.githubusercontent.com/istio/istio/release-1.32/samples/addons/kiali.yaml

aws eks create-addon --cluster-name eft-cluster --region us-east-1 \
  --addon-name amazon-cloudwatch-observability

aws cloudwatch put-dashboard --region us-east-1 \
  --dashboard-name "EFT-eft-cluster" \
  --dashboard-body file://monitoring/cloudwatch-dashboard.json
```

## Qué persiste y qué no

| Persiste en GitHub / nube | Solo en el equipo local |
|---|---|
| Código, manifiestos, workflows y docs | `.venv` (recrear con `pip install -r requirements.txt`) |
| Imágenes en Docker Hub (públicas) | Imágenes locales (se pueden `docker pull`) |
| Secrets y variables del repo | `~/.kube/config` (regenerar con `update-kubeconfig`) |
| Proyecto y configuración de SonarCloud | Credenciales temporales de AWS (expiran) |
| Clúster EKS (mientras el lab siga activo) | Docker Desktop y su configuración |

## Costos

El clúster y los nodos consumen créditos del Learner Lab. Para detener todo:

```bash
kubectl delete namespace microservices-demo
istioctl uninstall --purge -y
eksctl delete cluster --name eft-cluster --region us-east-1
```

# Estado de cierre de la EFT

Repo: https://github.com/0dr4d3kdb/EFTIngDevOps

Actualizado: 2026-12-09

Este archivo reemplaza la lista de pendientes original: todas las tareas de continuidad quedaron completadas y verificadas en el laboratorio.

## Checklist de cierre

- [x] **SonarCloud**: Automatic Analysis desactivado; el proyecto usa analisis por CI.
- [x] **Variable `APP_URL`**: cargada junto con `AWS_REGION`, `EKS_CLUSTER_NAME`, `SONAR_ORG` y `SONAR_PROJECT_KEY`.
- [x] **Secrets de Docker Hub, Snyk y Sonar**: configurados.
- [x] **Secrets AWS**: temporales del Learner Lab cargados para el CD.
- [x] **Pipeline CI en verde**: en `main`, `develop` y en los PRs.
- [x] **CD en verde**: despliegue a EKS aprobado por el environment `production`.
- [x] **Clúster EKS operativo**: nodos `Ready` y pods `Running` (catalog 2/2, orders 1/1, Istio y Kiali).
- [x] **Proteccion de ramas**: `main` y `develop` exigen PR, checks y 1 aprobacion; force-push y borrado bloqueados.
- [x] **Environment `production`**: revision requerida por `RDTmc`.
- [x] **Flujo feature/hotfix con PRs reales**: PRs #6, #7 y #8 aprobados y mergeados.
- [x] **Prueba de aceptacion**: `health`, `products` y `orders` responden 200 por el ELB; entrada invalida responde 400.

## Evidencia de las corridas

| Que | Referencia |
|---|---|
| PR #7 feature -> develop | https://github.com/0dr4d3kdb/EFTIngDevOps/pull/7 |
| PR #6 hotfix -> main | https://github.com/0dr4d3kdb/EFTIngDevOps/pull/6 |
| PR #8 seguridad -> main | https://github.com/0dr4d3kdb/EFTIngDevOps/pull/8 |
| CI main (merge #8) | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48366994919 |
| CD a EKS | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48367426593 |
| CI develop | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48370018595 |

Las salidas de texto actualizadas estan en `docs/evidencias/` (pipeline, cobertura, Kubernetes, aceptacion y git log).

## Referencia historica: pasos manuales

1. SonarCloud -> Administration -> Analysis Method -> desactivar Automatic Analysis.
2. GitHub -> Settings -> Secrets and variables -> Actions -> cargar `APP_URL` y credenciales.
3. Actions -> CI/CD Microservicios EFT -> Run workflow.
4. Actions -> CD - Deploy a EKS -> aprobar `production`.
5. Si el cluster no esta disponible, seguir `docs/DESPLIEGUE.md`.

## Datos utiles

- App: http://a0ac5f9b11af54b79b2582e55ca2147f-1493963550.us-east-1.elb.amazonaws.com
- Kiali: http://a3185ed53bc36400baf072025f522f20-1607861123.us-east-1.elb.amazonaws.com:20001/kiali/
- Cluster: `eft-cluster` (us-east-1), nodegroup `ng-lab` (2 x t3.medium)

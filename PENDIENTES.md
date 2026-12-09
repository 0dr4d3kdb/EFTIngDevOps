# Estado de la EFT DOY0101 frente a la rúbrica

**Repo:** https://github.com/0dr4d3kdb/EFTIngDevOps
**Actualizado:** 2026-12-09
**Referencia:** `EFT_DOY0101_Estudiante.md` (rúbrica local, no versionada)

> Este documento reemplaza el checklist de cierre anterior. Ahora cruza el proyecto completo contra la pauta de la EFT y deja explícitas las brechas, las tareas y las evidencias que faltan.
>
> **Estado del entorno (2026-12-09):** las credenciales AWS fueron refrescadas. Se detuvieron las EC2 para evitar gasto de créditos (sin borrarlas): `app`, `monitoring`, `kafka-1`, `kafka-2` y los 2 nodos del nodegroup `ng-lab` (`i-06464472f31d09b2a`, `i-0c93389f489cd11dc`) quedaron en `stopping/stopped`. El clúster EKS, los LoadBalancers y el NAT Gateway siguen existiendo (recursos que el material indica borrar al terminar la práctica para no consumir créditos). Para la demo hay que iniciar nodos/recuperar el clúster y recapturar evidencias.

## 0. Resumen ejecutivo

| Área | Estado | Comentario |
|---|---|---|
| Repositorio y branching | Cumplido | `main`, `develop`, `feature/*`, `hotfix/*`; PRs #6, #7, #8 y #9 mergeados |
| CI | Cumplido | Corridas verdes en PRs, `main` y `develop` |
| CD | Parcial | Hubo despliegue exitoso, pero hoy el entorno no está operativo |
| Seguridad y calidad | Cumplido | SonarCloud, Snyk, Gitleaks, Trivy, protección de ramas y environment |
| Escalabilidad | Parcial | Réplicas y límites de recursos, pero sin HPA/autoscaling |
| Observabilidad | Parcial | Kiali, Prometheus y CloudWatch, sin alarmas ni métricas propias de la app |
| Evidencias | Parcial | `01` rota; `03`, `04` y `06` desactualizadas; faltan capturas |
| Formal y presentación | Parcial | Falta declaración de IA, reflexiones individuales y ensayo |

## 1. Matriz de cumplimiento — Encargo (20%)

| IE | Peso | Estado | Evidencia actual | Brecha / acción |
|---|---:|---|---|---|
| IE1 Modelos de ramificación | 1% | Cumplido | `docs/BRANCHING.md` compara Git Flow, GitHub Flow y trunk-based; justifica el modelo elegido | Ampliar en la defensa la aplicabilidad en contextos colaborativos |
| IE2 Repositorio con ramas estructuradas | 1% | Parcial | Ramas `main`, `develop`, `feature/*`, `hotfix/*` y protección real | No existe el tag `v1.0.0`, aunque la documentación lo menciona |
| IE3 Flujo colaborativo con Git | 1% | Cumplido | PRs #6, #7, #8 y #9; commits convencionales; `git log --graph` | Recapturar el grafo actualizado y capturas de los PRs |
| IE4 Flujo DevOps CI/CD | 2% | Cumplido | `.github/workflows/ci-cd.yml` + `cd.yml`; jobs de tests, contenedor, seguridad, Sonar, build/push y deploy | — |
| IE5 Convenciones y buenas prácticas | 2% | Parcial | `CONTRIBUTING.md`, plantilla de PR y `CODEOWNERS` | La guía dice *squash* pero se usaron *merge commits*; alinear la documentación |
| IE6 Contenedores | 2% | Cumplido | Dockerfiles multi-stage, non-root `10001`, `.dockerignore`, límites y probes | — |
| IE7 Pruebas automatizadas | 2% | Parcial | 12 pruebas unitarias, ejecución en host y dentro de contenedor, cobertura 89% | Falta una prueba de integración real `orders -> catalog` |
| IE8 Escalabilidad y seguridad | 2% | Parcial | Snyk, Gitleaks, Trivy, Sonar, secretos, branch protection y environment | Sin HPA/autoscaling; Dependabot alerts deshabilitadas |
| IE9 Despliegue automático | 2% | Parcial | CD histórico en verde con imagen por SHA y `rollout status` | Hoy no hay entorno vivo que demostrar; recuperar y recapturar |
| IE10 Orquestación de contenedores | 2% | Parcial | EKS con 2 nodos, Istio, LoadBalancer, réplicas, probes y límites | Sin HPA/PDB; evidencias de Kubernetes obsoletas |
| IE12 Métricas y dashboards | 2% | Parcial | Dashboard CloudWatch de CPU/memoria/pods/logs y Kiali | Faltan métricas de build, cobertura, errores y disponibilidad |
| IE13 Cumplimiento y auditoría | 1% | Parcial | Protección de ramas, environment con revisor, escaneos y smoke test | El smoke corre después del deploy; falta mapeo normativo |

## 2. Matriz de cumplimiento — Presentación (80%)

| IE | Peso | Estado | Evidencia actual | Brecha / acción |
|---|---:|---|---|---|
| IE1 Modelos de ramificación | 3% | Cumplido | `docs/BRANCHING.md` | Ensayar la comparación y la justificación |
| IE2 Repositorio estructurado | 4% | Parcial | Ramas, PRs y protección de ramas | Crear el tag `v1.0.0` y mostrar la protección real |
| IE3 Flujo Git | 3% | Cumplido | PRs #6–#9 y `git log --graph` | Capturas de PRs y grafo actualizado |
| IE6 Contenedores | 10% | Cumplido | Dockerfiles, imágenes en Docker Hub y `compose.yaml` | Preparar demo de build y ejecución |
| IE8 Escalabilidad y seguridad | 10% | Parcial | Escaneos y políticas fuertes; escalabilidad estática | Agregar HPA y demostrar escalado; mostrar escaneos |
| IE10 Orquestación | 15% | Parcial | EKS, Istio, LoadBalancer, réplicas y probes | Recapturar EKS/Istio/LB; idealmente HPA/PDB |
| IE11 Monitoreo y logging | 15% | Parcial | Kiali, Prometheus, CloudWatch Container Insights y logs | Sin alarmas; `/metrics` no existe; faltan capturas |
| IE14 Fundamentación | 10% | Parcial | `docs/PRESENTACION.md` con guion y banco de preguntas | Falta ensayo con evidencia concreta y ejemplos |
| IE15 Lenguaje técnico | 5% | Parcial | Documentación técnica del repo | Ensayo individual con terminología precisa |
| IE16 Dominio del tema | 5% | Parcial | Banco de preguntas inicial | Practicar respuestas y casos reales del proyecto |

## 3. Equivalencia de numeración IE

El enunciado y la pauta usan la misma sigla para conceptos distintos. Para la entrega y la defensa se usa la **pauta** como referencia; esta tabla aclara la equivalencia:

| IE pauta | Concepto en la pauta | Concepto en el enunciado |
|---|---|---|
| IE8 | Escalabilidad y seguridad en el pipeline | SonarQube + Snyk + Dependabot |
| IE9 | Despliegue automático y trazabilidad | Triggers en develop/PR y corte por seguridad |
| IE10 | Orquestación de contenedores | Despliegue continuo en Kubernetes |
| IE11 | Monitoreo y logging (solo presentación) | No tiene numeración equivalente explícita |
| IE12 | Métricas y dashboards | Istio + CloudWatch |
| IE13 | Cumplimiento y auditoría automatizada | Pruebas de aceptación + políticas de seguridad |

> `docs/EVIDENCIAS.md` sigue la numeración del enunciado. Debe reescribirse con la numeración de la pauta y esta tabla de equivalencias.

## 4. Backlog priorizado

### P0 — Bloqueantes para la demo

- [ ] Validar credenciales AWS: `aws sts get-caller-identity` debe confirmar la cuenta `590183680860`.
- [ ] Recuperar los nodos EKS: `kubectl get nodes` debe mostrar 2/2 `Ready`.
- [ ] Si los nodos están `NotReady`, iniciar las instancias o recrear el nodegroup `ng-lab`; si se recrean, reaplicar el fix de `kubelet` vía SSM.
- [ ] Verificar pods `Running` (catalog 2/2, orders 1/1, Istio y Kiali).
- [ ] Verificar `/health`, `/products`, `/orders` y Kiali con HTTP 200.
- [ ] Si cambia el ELB, actualizar `APP_URL`, `docs/DESPLIEGUE.md`, README y el QR de la demo.
- [ ] Actualizar los secrets AWS en GitHub y re-ejecutar el CD; aprobar el environment `production`.
- [ ] Regenerar `docs/evidencias/01-pipeline-ci.txt` (hoy contiene un error de red, no una corrida).
- [ ] Regenerar `docs/evidencias/03-kubernetes.txt` (pods y nodos obsoletos).
- [ ] Regenerar `docs/evidencias/04-aceptacion-smoke.txt` (entorno caído).
- [ ] Regenerar `docs/evidencias/06-git-log.txt` (capturado antes del PR #9 y sin tags).
- [ ] Revisar y refrescar `docs/evidencias/02-cobertura.txt` y `05-cloudwatch.txt`.
- [ ] Crear y publicar el tag `v1.0.0`.
- [ ] Habilitar Dependabot alerts y capturar la pantalla.
- [ ] Decidir qué hacer con los PRs Dependabot #1–#5 (actualizar, cerrar o dejar documentado).

### P1 — Brechas directas de la rúbrica

- [ ] **IE7:** agregar una prueba de integración real `orders -> catalog` sin mock, o un job de integración con `docker compose`.
- [ ] **IE13:** agregar un job de aceptación **pre-deploy** en CI: levantar `compose`, ejecutar `scripts/smoke.sh` y hacer que `build-push` dependa de él.
- [ ] **IE8:** agregar HPA para `catalog` (mínimo 2, máximo 4, CPU 70%) e instalar `metrics-server`.
- [ ] **IE8:** agregar `PodDisruptionBudget` y, si el laboratorio lo permite, ampliar el `maxSize` del nodegroup.
- [ ] **IE11:** agregar al menos una alarma CloudWatch (CPU alta, pods no listos o errores 5xx) y documentar la detección de anomalías.
- [ ] **IE11:** corregir `/metrics`: agregar `prometheus-fastapi-instrumentator` o quitar las anotaciones de Prometheus que hoy apuntan a un endpoint inexistente.
- [ ] **IE12:** ampliar el dashboard con build/cobertura/errores/disponibilidad, o documentar dónde se consultan (Actions, Sonar, Kiali, CloudWatch).
- [ ] **IE13:** crear `docs/CUMPLIMIENTO.md` con el mapeo de controles (ramas, revisiones, escaneos, secretos, aprobaciones) a estándares de seguridad.
- [ ] **Formal:** crear `docs/IA.md` con la declaración de herramientas de IA usadas y el propósito; cada integrante debe agregar su reflexión individual redactada sin IA.
- [ ] **Documentación:** reescribir `docs/EVIDENCIAS.md` con la numeración de la pauta y la tabla de equivalencias.
- [ ] **Documentación:** alinear `CONTRIBUTING.md` (squash vs merge commits), `BRANCHING.md` (protección de `develop`, check de Sonar y tag) y `PRESENTACION.md` (6–8 minutos, guion individual).
- [ ] **Documentación:** actualizar `CHANGELOG.md` con los PRs #7, #8 y #9 y la versión `1.0.0`.
- [ ] **Decisión:** hacer release `develop -> main` para exponer `/stock/bajo` y agregar la ruta `/stock` al `VirtualService`, o dejarlo como evidencia de feature en `develop`.

### P2 — Mejoras opcionales

- [ ] Agregar `NetworkPolicy`, `ServiceAccount`, `seccompProfile` y `readOnlyRootFilesystem`.
- [ ] Actualizar las acciones de los PRs Dependabot y re-ejecutar CI.
- [ ] Agregar `concurrency`, `timeout-minutes` y caché de Docker a los workflows.
- [ ] Actualizar `index.html` para usar rutas relativas o servirlo detrás del ingress.
- [ ] Limpieza final de AWS (cuando no se use): aplicar el control de costos del material (ver sección 8). Mantener EC2 detenidas (no borrar); al terminar la práctica borrar clúster/LB/addon y verificar. Revisar también EIP `54.157.227.230` y volumen `vol-09f941d48b6e1b7bb`.

## 5. Evidencias a recapturar

| Evidencia | Qué demuestra | Estado | Acción |
|---|---|---|---|
| `01-pipeline-ci.txt` | Corridas de GitHub Actions y estado de cada job | Rota: contiene `gh: error connecting to api.github.com` | Regenerar desde Actions o con `gh run list` |
| `02-cobertura.txt` | Pruebas locales y cobertura sobre 80% | Válida: 12 pruebas, 89% | Refrescar si cambia el código |
| `03-kubernetes.txt` | Nodos, pods, servicios, Istio y LoadBalancers | Obsoleta: muestra pods de ReplicaSets antiguos y nodos que hoy no están `Ready` | Regenerar después de recuperar el entorno |
| `04-aceptacion-smoke.txt` | `health`, `products`, `orders` 200 y entrada inválida 400 | Válida al momento de captura, pero el entorno está caído | Regenerar; incluir `/stock/bajo` si se hace release |
| `05-cloudwatch.txt` | Addon activo, log groups, dashboard y métricas | Válida pero antigua | Refrescar e incluir alarma si se agrega |
| `06-git-log.txt` | Historial y ramas | Previa al PR #9; muestra la rama `docs/evidencias-cierre` y no incluye tags | Regenerar después de actualizar `main` y crear el tag |

## 6. Capturas de pantalla pendientes

- [ ] Pipeline CI en verde en GitHub Actions.
- [ ] CD en verde con aprobación del environment.
- [ ] PRs #6, #7, #8 y #9 mergeados.
- [ ] Reglas de protección de `main` y `develop`.
- [ ] Quality Gate de SonarCloud en verde.
- [ ] Docker Hub con las dos imágenes públicas.
- [ ] `kubectl get nodes,pods` con 2/2 y pods `Running`.
- [ ] `/products` y `/orders` respondiendo por el ELB.
- [ ] Kiali: grafo de servicios y candado de mTLS.
- [ ] CloudWatch: CPU/memoria, logs y dashboard.
- [ ] Dependabot alerts activas.
- [ ] Tag `v1.0.0` visible.
- [ ] HPA y escalado (después de la mejora P1).

## 7. Requisitos formales de la rúbrica

- [ ] Declarar en el informe qué herramientas de IA se usaron y cómo se aplicaron.
- [ ] Incluir una reflexión individual de cada integrante, redactada sin IA.
- [ ] Entregar el enlace del repositorio en el AVA y enviar copia al correo del docente.
- [ ] Crear el tag de entrega (`v1.0.0`) y mantener la trazabilidad por SHA.
- [ ] Revisar que los commits expliquen cada paso y decisión relevante.

## 8. Control de costos / uso responsable (material de estudio)

> Basado en: `Guia_Alumno_CloudWatch.md` (Paso 9), `Guia_Alumno_Istio_Kiali.md` (Paso 7.5/8, “Lo MÁS caro”) y `EP3_DOY0101_Istio_CloudWatch_Estudiante.md` (IE6, limpieza verificada). No se incluyen prácticas fuera de ese material.

### 8.1 Estado aplicado (2026-12-09, sin borrar EC2)
- [x] EC2 detenidas (no terminadas): `app` (`i-0b04cae05d4d8f9bc`), `monitoring` (`i-046b4d80848ad09c9`), `kafka-1` (`i-0d3e3d015f8f752be`), `kafka-2` (`i-0fddeda37d6b21121`).
- [x] Nodos EKS detenidos (no borrados): `i-06464472f31d09b2a`, `i-0c93389f489cd11dc` (nodegroup `ng-lab`).
- [ ] Al retomar: iniciar las instancias necesarias y validar estado antes de la demo.

### 8.2 Limpieza al terminar la práctica (cuando no se use el clúster)
1. Borrar microservicios/namespace (si aplica): `kubectl delete namespace microservices-demo`.
2. Borrar el LoadBalancer de Kiali (los LoadBalancer cuestan mientras existan): `kubectl delete -f k8s/kiali-lb.yaml`.
3. Si se usó CloudWatch addon y se va a apagar el entorno: `aws eks delete-addon --cluster-name eft-cluster --addon-name amazon-cloudwatch-observability --region us-east-1`.
4. (Opcional, si lo indica el docente) Desinstalar Istio: `istioctl uninstall --purge -y` y `kubectl delete namespace istio-system`.
5. **Lo más caro: borrar el clúster EKS al terminar** (se lleva nodos/LB/addon asociados al clúster):
   - Si existe manifiesto eksctl: `eksctl delete cluster -f <archivo-cluster>.yaml --wait`
   - Alternativa equivalente: `eksctl delete cluster --name eft-cluster --region us-east-1 --wait`
6. **Verificación (evidencia de limpieza):** `aws eks list-clusters --region us-east-1` debe mostrar `clusters: []`.
7. Si un stack de CloudFormation queda colgado (material): `aws cloudformation delete-stack --stack-name eksctl-eft-cluster-cluster --region us-east-1`; si tiene termination protection, desactivarla primero y repetir. Regla: *delete > verificar que no queda stack > create*.

### 8.3 Regla operativa de costo (Learner Lab)
- **No usar = no dejar cobrando:** detener EC2 cuando no se usen; borrar clúster EKS/LB/addon al terminar la práctica.
- Antes de cada sesión: refrescar credenciales (`AWS Details`) y confirmar identidad (`aws sts get-caller-identity`).
- No crear roles IAM nuevos (usar `LabRole`/rol del lab, según material).

## 9. Runbook de recuperación del entorno

1. En AWS Academy: **Start Lab** y refrescar credenciales desde **AWS Details**.
2. Verificar acceso: `aws sts get-caller-identity`.
3. Iniciar las instancias detenidas (si aplica): nodos EKS `ng-lab` y, solo si se necesitan, `app/monitoring/kafka-*` (no borrarlas).
4. Reconectar `kubectl`: `aws eks update-kubeconfig --name eft-cluster --region us-east-1`.
5. Revisar nodos: `kubectl get nodes`. Si están `NotReady`, revisar kubelet/SSM o recrear el nodegroup.
6. Si se recrean los nodos, reaplicar el fix de `kubelet` vía SSM: unit con containerd, sin `docker.service`, sin `--container-runtime` ni `--network-plugin`; luego `systemctl enable --now kubelet`.
7. Verificar pods: `kubectl -n microservices-demo get pods`; si Istio no tiene endpoints, revisar `istiod` y los webhooks.
8. Actualizar los secrets AWS en GitHub y ejecutar el CD; aprobar el environment `production`.
9. Si cambia el ELB, actualizar `APP_URL`, `docs/DESPLIEGUE.md`, README y el QR.
10. Recapturar las evidencias `01`, `03`, `04` y `06`.
11. Al terminar la demo/práctica: aplicar la sección 8.2 (limpieza/verificación) para no consumir créditos.

## 10. Referencias verificadas

| Elemento | Referencia |
|---|---|
| PR feature -> develop | https://github.com/0dr4d3kdb/EFTIngDevOps/pull/7 |
| PR hotfix -> main | https://github.com/0dr4d3kdb/EFTIngDevOps/pull/6 |
| PR seguridad -> main | https://github.com/0dr4d3kdb/EFTIngDevOps/pull/8 |
| PR documentación -> main | https://github.com/0dr4d3kdb/EFTIngDevOps/pull/9 |
| CI `main` (merge #8) | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48366994919 |
| CI `main` (merge #9) | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48372374982 |
| CD a EKS | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48367426593 |
| CD a EKS (rerun) | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48372791399 |
| CI `develop` | https://github.com/0dr4d3kdb/EFTIngDevOps/actions/runs/48370018595 |
| SonarCloud | Quality Gate `OK` en `main` |
| Protección `main` y `develop` | PR obligatorio, 1 aprobación, 4 checks, strict, sin force-push ni borrado, conversaciones resueltas |
| Environment `production` | Revisor requerido: `RDTmc` |
| App | http://a0ac5f9b11af54b79b2582e55ca2147f-1493963550.us-east-1.elb.amazonaws.com |
| Kiali | http://a3185ed53bc36400baf072025f522f20-1607861123.us-east-1.elb.amazonaws.com:20001/kiali/ |
| Clúster | `eft-cluster` (us-east-1), nodegroup `ng-lab` (2 x t3.medium) |
| Tags | Ninguno publicado todavía |

## 11. Notas de mantenimiento

- `EFT_DOY0101_Estudiante.md` no se versiona en el repositorio.
- Los PRs Dependabot #1–#5 siguen abiertos y sus corridas fallan; no bloquean la entrega, pero conviene definir una política antes de la defensa.
- `docs/EVIDENCIAS.md` y `docs/PRESENTACION.md` requieren actualización, pero no se tocaron en este cambio.
- No hacer merge de este documento sin la aprobación de `RDTmc`, según la protección de `main`.

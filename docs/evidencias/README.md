# Evidencias de ejecución

Registros reales capturados durante el despliegue de la EFT (actualizados el 2026-12-09).

| Archivo | Qué demuestra |
|---|---|
| `01-pipeline-ci.txt` | Corridas del pipeline en GitHub Actions y estado de cada job |
| `02-cobertura.txt` | Pruebas locales con cobertura sobre 80% |
| `03-kubernetes.txt` | Nodos, pods 2/2 (sidecar Istio), servicios, recursos Istio y LoadBalancers |
| `04-aceptacion-smoke.txt` | Prueba de aceptación contra el ELB (200 en health/products/orders y 400 ante entrada inválida) |
| `05-cloudwatch.txt` | Addon de CloudWatch activo, log groups y dashboard |
| `06-git-log.txt` | Historial con ramas `main`, `develop`, `feature/*`, `hotfix/*` |

## Capturas recomendadas para la presentación

Adjuntar además capturas de pantalla de:

- Pipeline en verde en GitHub Actions.
- Reporte de SonarCloud (Quality Gate).
- Docker Hub con las dos imágenes públicas.
- `kubectl get pods` (2/2 Running).
- Navegador con `/products` y `/orders` respondiendo por el ELB.
- Kiali (grafo y candado de mTLS).
- CloudWatch (CPU/memoria y logs).

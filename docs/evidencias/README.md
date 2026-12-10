# Evidencias de ejecución (EFT DOY0101)

Evidencias capturadas el 2026-12-09, con el patrón de EP3: **capturas/artefactos + métricas cuantitativas + scripts reproducibles**, mapeados a la rúbrica.

## Automáticas (generadas por script)

| Archivo | Qué demuestra | IE |
|---|---|---|
| `00-resumen-captura.txt` | Resumen de la captura | — |
| `01-pipeline-ci.txt` | Corridas CI/CD, jobs, PRs y tags (API GitHub) | IE4, IE9 |
| `02-cobertura.txt` | Pytest + cobertura >= 80% | IE7 |
| `03-kubernetes.txt` | Nodos, pods 2/2, HPA/PDB, Istio, rollout | IE8, IE10 |
| `04-aceptacion-smoke.txt` | Smoke real contra ELB (200 + validación 4xx) | IE10, IE13 |
| `05-cloudwatch.txt` | Addon, log groups, dashboard, alarma, métricas | IE11, IE12 |
| `06-git-log.txt` | Historial de ramas/merges/tags | IE1, IE3 |
| `07-istio-metricas.txt` | p50/p95/p99 y req/s (Prometheus) | IE12 |
| `08-trafico.txt` | Carga generada para alimentar métricas | IE12 |
| `15-cloudwatch-cpu-memoria.png` | Widget CloudWatch CPU/memoria | IE12 |

## Manuales (captura de pantalla)

Guardar en esta carpeta con el nombre indicado: `02-ramas-prs-github.png`, `10-kiali-mtls.png`, `11-kiali-grafo.png`, `12-kiali-trafico.png`, `13-app-elb.png`, `14-dockerhub.png`, `16-cloudwatch-dashboard.png`, `17-cloudwatch-alarma.png`, `18-sonar-quality-gate.png`, `19-actions-ci-verde.png`. Ver detalle en `../EVIDENCIAS.md`.

## Reproducir

```powershell
powershell -ExecutionPolicy Bypass -File scripts/capturar-evidencias.ps1
```

Nota: `07-istio-metricas.txt` requiere generar tráfico durante unos minutos (`scripts/traffic.py`) para que Prometheus tenga muestras de latencia. `15-cloudwatch-cpu-memoria.png` se genera con `aws cloudwatch get-metric-widget-image`.

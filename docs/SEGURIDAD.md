# Seguridad del pipeline

## Herramientas

| Herramienta | Qué revisa | Dónde corta |
|---|---|---|
| **Gitleaks** | secretos y credenciales en el repo | hallazgo confirmado |
| **Snyk** | vulnerabilidades en dependencias Python | severidad `high` o superior |
| **Trivy** | CVEs en las imágenes Docker | severidad `CRITICAL` |
| **SonarCloud** | bugs, code smells, cobertura y Quality Gate | Quality Gate en rojo |
| **Dependabot** | actualizaciones de pip, actions y Docker | PR automático semanal |

## Flujo ante una vulnerabilidad

1. El pipeline falla y bloquea el build/publicación.
2. Se evalúa la severidad y si existe versión corregida.
3. Si existe: se actualiza la dependencia y se vuelve a ejecutar.
4. Si no existe: se registra una **aceptación de riesgo** con expiración en
   `.snyk`, explicando el alcance y la mitigación, y se revisa antes de expirar.

## Excepción vigente

| ID | Paquete | Motivo | Expira |
|---|---|---|---|
| `SNYK-PYTHON-HTTPX-23352778` | `httpx` | Sin versión corregida publicada (fix solo en `master`). Se usa únicamente para llamadas internas a `catalog` dentro del clúster. | 2027-03-31 |

> La excepción caduca automáticamente: si el upstream publica el fix, la política
> debe eliminarse y actualizarse la dependencia.

## Otras medidas

- Contenedores multi-stage y **non-root** (`USER 10001`).
- `runAsNonRoot`, `allowPrivilegeEscalation: false` y `drop: [ALL]` en Kubernetes.
- mTLS `STRICT` entre servicios con Istio.
- Environment `production` con aprobación manual para el despliegue.
- `CODEOWNERS` y plantilla de PR para revisión obligatoria.

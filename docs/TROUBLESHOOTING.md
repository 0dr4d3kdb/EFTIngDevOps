# Solución de problemas del pipeline

Registro de los fallos reales encontrados y cómo se resolvieron.

## 1. SonarCloud no indexa archivos (`sonar-scanner` exit code 3)

**Síntoma**: el job `Calidad (SonarCloud, Quality Gate)` falla, el proyecto
aparece con 0 medidas y 0 archivos analizados.

**Causa**: el proyecto tiene **Automatic Analysis** activo. SonarCloud rechaza
el análisis enviado por CI cuando el autoscan está habilitado.

**Solución** (en SonarCloud):
1. Entrar al proyecto `0dr4d3kdb_EFTIngDevOps`.
2. `Administration` → `Analysis Method`.
3. Desactivar **Automatic Analysis** y guardar.
4. Volver a ejecutar el pipeline.

**Verificación**: `https://sonarcloud.io/api/settings/values?component=0dr4d3kdb_EFTIngDevOps&keys=sonar.autoscan.enabled`
debe devolver `"value":"false"`.

## 2. Snyk falla con `httpx` (exit code 1)

**Síntoma**: `SNYK-PYTHON-HTTPX-23352778` — *Data Amplification* en `httpx`
(severidad high).

**Causa**: la vulnerabilidad afecta a **todas las versiones** de `httpx`
(`[0,]`) y el fix todavía no fue publicado (solo está en `master`).

**Solución**: aceptación de riesgo documentada en `.snyk` con expiración
(2027-03-31). Ver `docs/SEGURIDAD.md`.

## 3. Sonar no mapea la cobertura

**Síntoma**: aunque `pytest-cov` reporta 87.5%, Sonar muestra 0% de cobertura.

**Causa**: `coverage.xml` se generaba con rutas absolutas o con dos raíces
(`catalog` y `orders`), que Sonar no puede asociar a los archivos del proyecto.

**Solución**:
- `.coveragerc` con `relative_files = True`.
- `pytest --cov=.` para tener una sola raíz y rutas `catalog/main.py`,
  `orders/main.py`.

## 4. Pods en `CreateContainerConfigError`

**Síntoma**: `container has runAsNonRoot and image has non-numeric user
(appuser)`.

**Solución**: Dockerfiles con UID/GID numéricos (`USER 10001`) y grupos
`--gid 10001`.

## 5. `GET /orders` devolvía listas distintas

**Síntoma**: con 2 réplicas de `orders`, cada réplica tenía su propio estado en
memoria.

**Solución**: `orders` con 1 réplica (el estado es en memoria). `catalog`
mantiene 2 réplicas.

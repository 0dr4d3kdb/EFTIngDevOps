# Modelo de ramificación y flujo de trabajo

## 1. Comparación de modelos

| Modelo | Fortalezas | Debilidades | Uso en este proyecto |
|---|---|---|---|
| **Git Flow** | Ramas `feature/*`, `release/*`, `hotfix/*`; ordenado | Muchas ramas, integración tardía | Base del esquema elegido |
| **GitHub Flow** | Simple: rama corta + PR a `main` | Requiere CI fuerte | Complementa el flujo |
| **Trunk-Based (TBD)** | Integración continua real | Exige tests/feature flags maduros | Enfoque del curso |

## 2. Modelo elegido: Git Flow simplificado con ramas cortas

- **`main`**: siempre desplegable. Protegida (PR + revisión + CI).
- **`develop`**: integración del trabajo en curso.
- **`feature/<descripcion>`**: nueva funcionalidad. Sale de `develop`, vuelve por PR.
- **`hotfix/<descripcion>`**: corrección urgente. Sale de `main`, vuelve por PR a `main` y `develop`.

### Convención de nombres

```
feature/agregar-endpoint-stock
hotfix/corregir-health-orders
```

### Propósito de cada rama

| Rama | Propósito | Nace de | Merge hacia |
|---|---|---|---|
| `main` | Código en producción | — | — |
| `develop` | Integración continua | `main` | `main` (release) |
| `feature/*` | Nueva característica | `develop` | `develop` |
| `hotfix/*` | Corrección urgente | `main` | `main` y `develop` |

### Flujo de una feature (IE3)

```bash
git checkout develop
git pull origin develop
git checkout -b feature/agregar-endpoint-stock
# cambios + pruebas
git add .
git commit -m "feat(catalog): agrega endpoint de stock"
git push -u origin feature/agregar-endpoint-stock
# Pull Request: feature/... -> develop
```

### Flujo de un hotfix (IE3)

```bash
git checkout main
git pull origin main
git checkout -b hotfix/corregir-health-orders
# corrección + pruebas
git commit -m "fix(orders): corrige health check"
git push -u origin hotfix/corregir-health-orders
# Pull Request: hotfix/... -> main (y luego main -> develop)
```

### Trazabilidad

```bash
git log --oneline --graph --all
git tag -a v1.0.0 -m "Entrega EFT"
```

## 3. Protecciones de rama (GitHub)

En **Settings → Branches** para `main`:
- Requerir Pull Request antes de merge.
- Requerir 1 aprobación (CODEOWNERS).
- Requerir que los checks del CI pasen.
- Bloquear force-push y borrado.

## 4. Mapa con los indicadores

| Indicador | Evidencia |
|---|---|
| IL1.1 / IE1 | Este documento + ramas reales en el repo |
| IL1.2 / IE3 | PRs de feature y hotfix + `git log --graph` |
| IL1.3 / IE5 | `docs/CONTRIBUTING.md`, plantilla de PR, README |

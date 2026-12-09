# Guía de contribución

## Convención de commits (Conventional Commits)

```
<tipo>(<alcance>): <descripcion corta>
```

| Tipo | Uso |
|---|---|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de bug |
| `docs` | Documentación |
| `test` | Pruebas |
| `ci` | Cambios en CI/CD |
| `chore` | Mantenimiento / infraestructura |

## Ramas

- `main` protegida.
- `develop` integración.
- `feature/*` y `hotfix/*` de vida corta (ver `docs/BRANCHING.md`).

## Pull Requests

1. Crear rama desde `develop` (feature) o `main` (hotfix).
2. Implementar el cambio con pruebas.
3. Abrir PR usando la plantilla.
4. Verificar que el pipeline de CI pase en verde.
5. Solicitar revisión (CODEOWNERS).
6. Merge con **Squash and merge**.

## Calidad mínima antes de un PR

```bash
python -m pytest tests/ -v --cov=catalog --cov=orders --cov-fail-under=80
```

Debe pasar todo y mantener la cobertura sobre 80%.

## Seguridad

- No subir secretos ni credenciales al repo.
- Usar secretos de GitHub Actions para tokens.
- Revisar alertas de Dependabot y Snyk.

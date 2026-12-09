# Pendientes para continuar mañana

Repo: https://github.com/0dr4d3kdb/EFTIngDevOps

## 1. Desactivar Automatic Analysis en SonarCloud

1. Abrir: https://sonarcloud.io/project/administration?id=0dr4d3kdb_EFTIngDevOps
2. Ir a **Analysis Method**.
3. Desactivar **Automatic Analysis** y guardar.

## 2. Cargar la variable APP_URL

GitHub → Settings → Secrets and variables → Actions → **Variables** → New repository variable:

- Nombre: `APP_URL`
- Valor: `http://a0ac5f9b11af54b79b2582e55ca2147f-1493963550.us-east-1.elb.amazonaws.com`

## 3. Relanzar el pipeline

GitHub → Actions → **CI/CD Microservicios EFT** → Run workflow (rama `develop`).

Debe quedar todo en verde, incluido el job de Sonar.

## 4. (Opcional) Ejecutar el CD

Solo si quieres una corrida de despliegue en verde:

1. Refrescar credenciales en AWS Academy → AWS Details → Show.
2. Cargar secrets: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`.
3. Variables: `AWS_REGION=us-east-1`, `EKS_CLUSTER_NAME=eft-cluster`.
4. Actions → **CD - Deploy a EKS** → Run workflow → aprobar `production`.

## 5. Si el clúster no está disponible

Seguir `docs/DESPLIEGUE.md` (reconexión o recreación del clúster).

## Datos útiles

- App: http://a0ac5f9b11af54b79b2582e55ca2147f-1493963550.us-east-1.elb.amazonaws.com
- Kiali: http://a3185ed53bc36400baf072025f522f20-1607861123.us-east-1.elb.amazonaws.com:20001/kiali/

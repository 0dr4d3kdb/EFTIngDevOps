#!/usr/bin/env bash
# Prueba de aceptación (smoke test) de los microservicios.
# Uso: ./smoke.sh http://TU_LOADBALANCER
set -euo pipefail

BASE="${1:-http://localhost}"

echo "== Health =="
curl -fsS "$BASE/health"
echo

echo "== Listar productos =="
curl -fsS "$BASE/products"
echo

echo "== Crear pedido =="
curl -fsS -X POST "$BASE/orders?product_id=p1&quantity=2"
echo

echo "== Listar pedidos =="
curl -fsS "$BASE/orders"
echo

echo "SMOKE OK"

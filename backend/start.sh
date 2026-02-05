#!/bin/bash
# Script para iniciar el backend de PDF_IA

cd "$(dirname "$0")"
echo "🚀 Iniciando backend FastAPI..."
./venv/bin/uvicorn app.main:app --reload --host 127.0.0.1 --port 8001

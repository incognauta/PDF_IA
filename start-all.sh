#!/bin/bash
# Script para iniciar ambos servidores (backend y frontend) en paralelo

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "🚀 Iniciando PDF_IA..."
echo "================================"

# Iniciar backend en background
echo "📦 Iniciando backend (puerto 8001)..."
cd "$SCRIPT_DIR/backend"
./venv/bin/uvicorn app.main:app --reload --host 127.0.0.1 --port 8001 &
BACKEND_PID=$!

# Esperar un poco para que el backend inicie
sleep 2

# Iniciar frontend en background
echo "🎨 Iniciando frontend (puerto 5173)..."
cd "$SCRIPT_DIR/frontend"
npm run dev &
FRONTEND_PID=$!

echo ""
echo "✅ Servidores iniciados:"
echo "   Backend:  http://127.0.0.1:8001"
echo "   Frontend: http://localhost:5173"
echo ""
echo "💡 Presiona Ctrl+C para detener ambos servidores"
echo "================================"

# Esperar a que el usuario presione Ctrl+C
trap "echo ''; echo '🛑 Deteniendo servidores...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT

# Mantener el script corriendo
wait

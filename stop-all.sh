#!/bin/bash
# Script para detener todos los servidores de PDF_IA

echo "🛑 Deteniendo servidores PDF_IA..."

# Detener backend
pkill -f "uvicorn.*app.main:app" && echo "✅ Backend detenido" || echo "⚠️  Backend no estaba corriendo"

# Detener frontend
pkill -f "vite" && echo "✅ Frontend detenido" || echo "⚠️  Frontend no estaba corriendo"

echo "✅ Servidores detenidos"

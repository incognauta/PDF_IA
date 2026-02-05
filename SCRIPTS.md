# 🚀 Scripts y Aliases - PDF_IA

## Scripts Disponibles

### Iniciar Servidores

```bash
# Iniciar ambos servidores (recomendado)
./start-all.sh

# O iniciar individualmente:
cd backend && ./start.sh    # Solo backend
cd frontend && ./start.sh   # Solo frontend
```

### Detener Servidores

```bash
./stop-all.sh
```

---

## Aliases de Terminal (ya configurados en tu `.zshrc`)

### Navegación Rápida
```bash
cdpdf           # Ir a la carpeta del proyecto
```

### Gestión de Servidores
```bash
pdf-start       # Iniciar backend + frontend
pdf-stop        # Detener todos los servidores
pdf-restart     # Reiniciar todo (detener + iniciar)
pdf-status      # Ver estado de los servidores
```

### Servidores Individuales
```bash
pdf-backend     # Iniciar solo backend (puerto 8001)
pdf-frontend    # Iniciar solo frontend (puerto 5173)
```

### Utilidades
```bash
pdf-open        # Abrir la app en el navegador
pdf-logs        # Ver logs del backend en tiempo real
```

---

## Ejemplos de Uso

### 🎯 Workflow Típico

```bash
# 1. Ir al proyecto
cdpdf

# 2. Iniciar todo
pdf-start

# 3. Abrir en navegador (en otra terminal)
pdf-open

# 4. Ver estado
pdf-status

# 5. Al terminar
pdf-stop
```

### 🔧 Desarrollo

```bash
# Iniciar solo el backend (si el frontend ya está corriendo)
pdf-backend

# Ver logs en tiempo real
pdf-logs

# Reiniciar si hay cambios importantes
pdf-restart
```

### 🐛 Solución de Problemas

```bash
# Si algo no funciona, detener todo y reiniciar
pdf-stop
sleep 2
pdf-start

# Verificar que todo esté corriendo
pdf-status
```

---

## 🎨 Salida de `pdf-status`

```bash
$ pdf-status
Backend:
✅ Corriendo en http://127.0.0.1:8001
Frontend:
✅ Corriendo en http://localhost:5173
```

---

## 📝 Notas

- Los aliases están configurados en `~/.zshrc`
- Los scripts están en la raíz del proyecto
- **Backend:** Puerto 8001
- **Frontend:** Puerto 5173
- **Docs API:** http://127.0.0.1:8001/docs

---

## ⚡ Tips Pro

```bash
# Alias personalizado para desarrollo completo
alias pdf-dev='cdpdf && pdf-start && pdf-open'

# Ver procesos de Python/Node relacionados
alias pdf-ps='ps aux | grep -E "(uvicorn|vite)" | grep -v grep'

# Limpiar todo (matar procesos huérfanos)
alias pdf-clean='pkill -9 -f "uvicorn|vite"'
```

---

## 🔄 Actualizar Aliases

Si quieres agregar más aliases, edita `~/.zshrc`:

```bash
nano ~/.zshrc
# O
code ~/.zshrc

# Después de editar, recarga:
source ~/.zshrc
```

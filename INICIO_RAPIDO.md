# 🚀 GUÍA RÁPIDA DE INICIO - WorkoutMetrics

## Iniciar el Proyecto Completo

### 1️⃣ Backend (Django API)

En la terminal principal:

```bash
# Asegúrate de estar en el directorio raíz del proyecto
cd "C:\Users\magda\OneDrive - Universidad Tecmilenio\Tecmi\App  WorkoutMetrics"

# Activar entorno virtual (si no está activo)
venv\Scripts\activate

# Iniciar servidor Django
python manage.py runserver
```

✅ El backend estará corriendo en: **http://127.0.0.1:8000**

### 2️⃣ Frontend (React)

En una **NUEVA terminal** (PowerShell):

```bash
# Navegar a la carpeta frontend
cd "C:\Users\magda\OneDrive - Universidad Tecmilenio\Tecmi\App  WorkoutMetrics\frontend"

# Instalar dependencias (solo la primera vez)
npm install

# Iniciar aplicación React
npm start
```

✅ El frontend se abrirá automáticamente en: **http://localhost:3000**

## 🔐 Credenciales de Acceso

**Usuario administrador:**
- Usuario: `admin`
- Contraseña: `admin123`

O crea tu propia cuenta desde la pantalla de registro.

## 📍 URLs Importantes

### Backend:
- API: http://127.0.0.1:8000/api/
- Admin: http://127.0.0.1:8000/admin/
- Documentación (Swagger): http://127.0.0.1:8000/api/docs/

### Frontend:
- Aplicación: http://localhost:3000
- Login: http://localhost:3000/login
- Dashboard: http://localhost:3000/dashboard

## ⚡ Comandos Útiles

### Backend:
```bash
# Crear superusuario
python manage.py createsuperuser

# Hacer migraciones
python manage.py makemigrations
python manage.py migrate

# Cargar datos iniciales
$env:PYTHONIOENCODING="utf-8" ; python manage.py shell -c "exec(open('api/load_initial_data.py', encoding='utf-8').read())"
```

### Frontend:
```bash
# Instalar dependencias
npm install

# Iniciar desarrollo
npm start

# Compilar para producción
npm run build
```

## 🛠️ Tecnologías

### Backend:
- Django 4.2.7
- Django REST Framework
- JWT Authentication
- PostgreSQL/SQLite

### Frontend:
- React 18.2
- React Router DOM
- Context API
- CSS3 moderno

## 📁 Estructura del Proyecto

```
WorkoutMetrics/
├── api/                      # Aplicación Django
├── workoutmetrics/           # Configuración Django
├── frontend/                 # Aplicación React
│   ├── public/
│   ├── src/
│   │   ├── components/      # Componentes reutilizables
│   │   ├── pages/           # Páginas principales
│   │   ├── context/         # Context API
│   │   └── services/        # Servicios API
│   └── package.json
├── venv/                     # Entorno virtual Python
├── db.sqlite3               # Base de datos
├── manage.py
└── requirements.txt
```

## ❓ Solución de Problemas

### Backend no inicia:
```bash
# Verifica que el entorno virtual esté activo
venv\Scripts\activate

# Reinstala dependencias si es necesario
pip install -r requirements.txt
```

### Frontend no inicia:
```bash
# Borra node_modules y reinstala
cd frontend
rm -r node_modules
npm install
```

### Error de CORS:
- ✅ Ya está configurado para permitir todos los orígenes
- Verifica que el backend esté corriendo en http://127.0.0.1:8000

### No puedo hacer login:
1. Verifica que el backend esté corriendo
2. Revisa las credenciales
3. Borra el localStorage del navegador (F12 > Application > Local Storage > Clear)

## 🎯 Características Principales

### ✅ Autenticación
- Login y registro de usuarios
- JWT tokens con refresh automático
- Protección de rutas privadas

### ✅ Dashboard
- Estadísticas de entrenamientos
- Entrenamientos recientes
- Récords personales

### ✅ Ejercicios
- Catálogo global de ejercicios
- Crear ejercicios personalizados
- Filtros por categoría y tipo
- Búsqueda por nombre

### ✅ Entrenamientos
- Crear sesiones completas
- Agregar múltiples ejercicios
- Registrar series, repeticiones y peso
- Cálculo automático de volumen
- Ver detalle completo

### ✅ Métricas Automáticas
- Volumen de entrenamiento
- 1RM estimado (fórmula de Epley)
- Detección automática de récords
- Estadísticas por ejercicio

## 🚀 ¡Listo para Empezar!

1. Inicia el backend: `python manage.py runserver`
2. En otra terminal, inicia el frontend: `npm start`
3. Abre http://localhost:3000 en tu navegador
4. Crea una cuenta o usa las credenciales de admin
5. ¡Comienza a registrar tus entrenamientos! 💪

---

**WorkoutMetrics** - Transforma tus datos de entrenamiento en resultados


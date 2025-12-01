# 🚀 Guía Rápida de Inicio - WorkoutMetrics

## ⚡ Inicio Rápido (5 minutos)

### Windows PowerShell

```powershell
# 1. Ejecutar script de instalación automática
.\setup.ps1

# 2. Iniciar el servidor
python manage.py runserver

# 3. Abrir en navegador
# http://localhost:8000/api/docs/
```

### Manual

```bash
# 1. Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar base de datos
python manage.py makemigrations
python manage.py migrate

# 4. Cargar datos iniciales
Get-Content api\load_initial_data.py | python manage.py shell

# 5. Iniciar servidor
python manage.py runserver
```

## 🔑 Credenciales por Defecto

**Administrador:**
- Usuario: `admin`
- Contraseña: `admin123`

## 📍 URLs Importantes

- **API Docs (Swagger)**: http://localhost:8000/api/docs/
- **Admin Panel**: http://localhost:8000/admin/
- **API Base**: http://localhost:8000/api/

## 🧪 Probar la API

### 1. Registrar Usuario

```bash
curl -X POST http://localhost:8000/api/auth/register/ ^
  -H "Content-Type: application/json" ^
  -d "{\"username\":\"atleta1\",\"email\":\"atleta1@test.com\",\"password\":\"Pass123!\",\"password2\":\"Pass123!\",\"first_name\":\"Test\",\"last_name\":\"User\",\"preferred_unit\":\"kg\"}"
```

### 2. Login

```bash
curl -X POST http://localhost:8000/api/auth/login/ ^
  -H "Content-Type: application/json" ^
  -d "{\"username\":\"atleta1\",\"password\":\"Pass123!\"}"
```

### 3. Ver Dashboard

```bash
curl http://localhost:8000/api/dashboard/ ^
  -H "Authorization: Bearer TU_TOKEN_AQUI"
```

## 📊 Estructura del Proyecto

```
WorkoutMetrics/
├── api/                      # Aplicación principal
│   ├── models.py            # Modelos de base de datos
│   ├── serializers.py       # Serializadores
│   ├── views.py             # Vistas y lógica de negocio
│   ├── urls.py              # Rutas de la API
│   ├── permissions.py       # Permisos personalizados
│   ├── admin.py             # Configuración del admin
│   └── tests.py             # Pruebas unitarias
├── workoutmetrics/          # Configuración del proyecto
│   ├── settings.py          # Configuración principal
│   ├── urls.py              # URLs principales
│   └── wsgi.py              # WSGI para producción
├── manage.py                # Comando de Django
├── requirements.txt         # Dependencias
├── README.md               # Documentación completa
└── setup.ps1               # Script de instalación
```

## 🎯 Flujo de Trabajo Típico

1. **Usuario se registra** → `/api/auth/register/`
2. **Inicia sesión** → `/api/auth/login/` (obtiene JWT token)
3. **Ve ejercicios disponibles** → `/api/exercises/`
4. **Crea sesión de entrenamiento** → `/api/workouts/`
5. **La API automáticamente**:
   - Calcula volumen total
   - Estima 1RM
   - Detecta récords personales
6. **Usuario ve su progreso** → `/api/dashboard/` y `/api/progress/{exercise_id}/`

## 💡 Características Principales

✅ **Autenticación JWT** - Segura y sin estado  
✅ **Cálculo automático** - Volumen, 1RM, récords  
✅ **Permisos por rol** - Atleta vs Administrador  
✅ **API REST completa** - CRUD para todos los recursos  
✅ **Documentación interactiva** - Swagger UI  
✅ **Base de datos relacional** - SQLite (dev) / PostgreSQL (prod)  

## 🐛 Solución de Problemas

### Error: "No module named 'decouple'"
```bash
pip install python-decouple
```

### Error: "Unable to create migrations"
```bash
python manage.py makemigrations api
python manage.py migrate
```

### Error de permisos en PowerShell
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## 📖 Documentación Completa

Ver `README.md` para documentación completa y ejemplos detallados.

## 🔄 Comandos Útiles

```bash
# Crear superusuario
python manage.py createsuperuser

# Ejecutar pruebas
python manage.py test api

# Crear nueva migración
python manage.py makemigrations

# Ver SQL de migraciones
python manage.py sqlmigrate api 0001

# Shell interactivo
python manage.py shell

# Colectar archivos estáticos
python manage.py collectstatic
```

## 🌐 Integración con React

```javascript
// Ejemplo de configuración de Axios
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
  }
});

// Interceptor para agregar token
api.interceptors.request.use(config => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;
```

---

**¿Necesitas ayuda?** Consulta el README.md o la documentación en `/api/docs/`


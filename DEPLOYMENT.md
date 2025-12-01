# WorkoutMetrics API - Instrucciones de Despliegue

## 🚀 Pasos para Iniciar el Proyecto

### 1️⃣ Instalación Automática (Recomendado)

```powershell
# Windows PowerShell
.\setup.ps1
```

### 2️⃣ Instalación Manual

```bash
# Activar entorno virtual
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Crear migraciones
python manage.py makemigrations
python manage.py migrate

# Cargar datos iniciales
Get-Content api\load_initial_data.py | python manage.py shell

# Iniciar servidor
python manage.py runserver
```

## 📦 Estructura Creada

✅ **Modelos de Base de Datos**
- User (Usuario personalizado con roles)
- Exercise (Ejercicios globales y personalizados)
- ExerciseCategory (Categorías)
- MuscleGroup (Grupos musculares)
- WorkoutSession (Sesiones de entrenamiento)
- ExerciseLog (Ejercicios en sesión)
- SetLog (Series individuales)
- PersonalRecord (Récords personales)

✅ **Serializers**
- Conversión automática JSON ↔ Modelos Django
- Validación de datos
- Serialización anidada para estructuras complejas

✅ **Views & ViewSets**
- UserRegistrationView
- UserProfileView
- ExerciseViewSet (CRUD completo)
- WorkoutSessionViewSet (con detección de PRs)
- PersonalRecordViewSet
- DashboardView (estadísticas)
- ExerciseProgressView (progreso temporal)

✅ **Sistema de Autenticación**
- JWT (Access + Refresh tokens)
- Permisos personalizados por rol
- IsOwnerOrAdmin
- IsAdminOrReadOnly
- CanCreateExercise

✅ **Endpoints API**
```
/api/auth/register/          - Registro
/api/auth/login/             - Login (JWT)
/api/auth/refresh/           - Refrescar token
/api/profile/                - Perfil usuario
/api/exercises/              - CRUD ejercicios
/api/workouts/               - CRUD sesiones
/api/records/                - Récords personales
/api/dashboard/              - Estadísticas
/api/progress/{id}/          - Progreso ejercicio
/api/categories/             - Categorías
/api/muscle-groups/          - Grupos musculares
/api/docs/                   - Documentación Swagger
```

✅ **Cálculos Automáticos**
- Volumen de entrenamiento: series × reps × peso
- 1RM estimado: Fórmula de Epley
- Detección automática de récords personales
- Estadísticas agregadas por período

✅ **Configuración**
- CORS habilitado para React
- Paginación configurada
- Documentación con drf-spectacular
- Admin de Django personalizado
- Señales para actualización automática

## 🎯 Funcionalidades Implementadas

### Para Atletas
- ✅ Registro y autenticación
- ✅ Crear ejercicios personalizados
- ✅ Registrar sesiones de entrenamiento
- ✅ Ver ejercicios globales
- ✅ Dashboard con estadísticas personales
- ✅ Gráficos de progreso por ejercicio
- ✅ Récords personales automáticos
- ✅ Cálculo de 1RM y volumen

### Para Administradores
- ✅ Gestión de catálogos globales
- ✅ Crear ejercicios globales
- ✅ Gestionar categorías y grupos musculares
- ✅ Acceso total al admin de Django
- ✅ Ver datos de todos los usuarios

## 🔐 Seguridad Implementada

- ✅ Autenticación JWT
- ✅ Permisos basados en roles
- ✅ Usuarios solo acceden a sus datos
- ✅ Validación de contraseñas robustas
- ✅ CORS configurado
- ✅ Protección CSRF

## 📚 Archivos de Documentación

- `README.md` - Documentación completa
- `QUICKSTART.md` - Guía rápida de inicio
- `API_REFERENCE.json` - Referencia de endpoints
- `/api/docs/` - Documentación interactiva Swagger

## 🧪 Testing

```bash
python manage.py test api
```

## 📊 Base de Datos

Por defecto usa SQLite para desarrollo. Para producción:

1. Instalar PostgreSQL
2. Configurar variables en `.env`:
```env
DB_ENGINE=django.db.backends.postgresql
DB_NAME=workoutmetrics_db
DB_USER=postgres
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=5432
```

## 🌐 Integración con React

La API está lista para conectarse con React:
- CORS configurado para localhost:3000
- JWT tokens para autenticación
- Respuestas JSON estandarizadas
- Documentación completa de endpoints

## ⚡ Próximos Pasos

1. **Iniciar el servidor**: `python manage.py runserver`
2. **Acceder a la documentación**: http://localhost:8000/api/docs/
3. **Login como admin**: admin / admin123
4. **Explorar los endpoints** en Swagger UI
5. **Conectar con React** (frontend)

## 📞 Soporte

Para preguntas sobre la implementación, consultar:
- README.md - Documentación completa
- QUICKSTART.md - Guía rápida
- /api/docs/ - Documentación interactiva

---

✨ **WorkoutMetrics API v1.0 - ¡Lista para usar!**


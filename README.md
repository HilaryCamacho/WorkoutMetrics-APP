# WorkoutMetrics API

Plataforma avanzada de rendimiento deportivo desarrollada con Django REST Framework.

## 🚀 Características

- **Autenticación JWT**: Sistema de autenticación seguro con tokens
- **Gestión de Ejercicios**: Catálogo global y ejercicios personalizados
- **Registro de Entrenamientos**: Registra sesiones con series, repeticiones y peso
- **Cálculo Automático de Métricas**:
  - Volumen de entrenamiento (series × reps × peso)
  - 1RM estimado (fórmula de Epley)
  - Récords personales automáticos
- **Dashboard Analítico**: Visualización de progreso y estadísticas
- **Sistema de Permisos**: Roles de Atleta y Administrador
- **API REST Completa**: Documentación con Swagger/OpenAPI

## 📋 Requisitos Previos

- Python 3.8+
- PostgreSQL 12+ (o SQLite para desarrollo)
- pip y virtualenv

## 🛠️ Instalación

### 1. Clonar el repositorio y crear entorno virtual

```bash
cd "App  WorkoutMetrics"
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Crear un archivo `.env` en la raíz del proyecto (puedes copiar `.env.example`):

```env
SECRET_KEY=tu-clave-secreta-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Para SQLite (desarrollo)
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# Para PostgreSQL (producción)
# DB_ENGINE=django.db.backends.postgresql
# DB_NAME=workoutmetrics_db
# DB_USER=postgres
# DB_PASSWORD=tu-password
# DB_HOST=localhost
# DB_PORT=5432

JWT_ACCESS_TOKEN_LIFETIME=60
JWT_REFRESH_TOKEN_LIFETIME=1440
```

### 4. Ejecutar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear superusuario

```bash
python manage.py createsuperuser
```

### 6. Cargar datos iniciales (opcional)

```bash
python manage.py loaddata initial_data
```

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

La API estará disponible en: `http://localhost:8000/api/`

## 📚 Documentación de la API

### Swagger UI (Interactiva)
```
http://localhost:8000/api/docs/
```

### Panel de Administración
```
http://localhost:8000/admin/
```

## 🔑 Endpoints Principales

### Autenticación

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Registrar nuevo usuario |
| POST | `/api/auth/login/` | Iniciar sesión (obtener tokens) |
| POST | `/api/auth/refresh/` | Refrescar token de acceso |

### Perfil de Usuario

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/profile/` | Obtener perfil del usuario actual |
| PUT/PATCH | `/api/profile/` | Actualizar perfil |

### Ejercicios

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/exercises/` | Listar ejercicios (globales + personalizados) |
| POST | `/api/exercises/` | Crear ejercicio personalizado |
| GET | `/api/exercises/{id}/` | Detalle de ejercicio |
| PUT/PATCH | `/api/exercises/{id}/` | Actualizar ejercicio |
| DELETE | `/api/exercises/{id}/` | Eliminar ejercicio |
| GET | `/api/exercises/global_exercises/` | Solo ejercicios globales |
| GET | `/api/exercises/my_exercises/` | Solo ejercicios personalizados |
| GET | `/api/exercises/{id}/stats/` | Estadísticas del ejercicio |

### Sesiones de Entrenamiento

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/workouts/` | Listar sesiones |
| POST | `/api/workouts/` | Crear sesión con ejercicios y series |
| GET | `/api/workouts/{id}/` | Detalle de sesión |
| PUT/PATCH | `/api/workouts/{id}/` | Actualizar sesión |
| DELETE | `/api/workouts/{id}/` | Eliminar sesión |
| GET | `/api/workouts/recent/` | Sesiones recientes (últimos 30 días) |
| POST | `/api/workouts/{id}/recalculate_volume/` | Recalcular volumen |

### Récords Personales

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/records/` | Listar récords personales |
| GET | `/api/records/{id}/` | Detalle de récord |
| GET | `/api/records/by_exercise/?exercise_id={id}` | Récords de un ejercicio |

### Dashboard y Métricas

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/dashboard/?days=90` | Estadísticas generales |
| GET | `/api/progress/{exercise_id}/?days=180` | Progreso de ejercicio |

### Catálogos (Admin)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET/POST | `/api/categories/` | Categorías de ejercicios |
| GET/POST | `/api/muscle-groups/` | Grupos musculares |

## 📝 Ejemplos de Uso

### 1. Registrar Usuario

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "atleta1",
    "email": "atleta1@example.com",
    "password": "Password123!",
    "password2": "Password123!",
    "first_name": "Juan",
    "last_name": "Pérez",
    "preferred_unit": "kg"
  }'
```

### 2. Iniciar Sesión

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "atleta1",
    "password": "Password123!"
  }'
```

Respuesta:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3. Crear Sesión de Entrenamiento

```bash
curl -X POST http://localhost:8000/api/workouts/ \
  -H "Authorization: Bearer {tu_token_de_acceso}" \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2024-01-15",
    "title": "Día de Pecho",
    "duration_minutes": 60,
    "exercise_logs": [
      {
        "exercise": 1,
        "order": 1,
        "notes": "Buen peso",
        "sets": [
          {"set_number": 1, "reps": 10, "weight": 100},
          {"set_number": 2, "reps": 8, "weight": 110},
          {"set_number": 3, "reps": 6, "weight": 120}
        ]
      }
    ]
  }'
```

### 4. Obtener Dashboard

```bash
curl -X GET "http://localhost:8000/api/dashboard/?days=90" \
  -H "Authorization: Bearer {tu_token_de_acceso}"
```

### 5. Ver Progreso de Ejercicio

```bash
curl -X GET "http://localhost:8000/api/progress/1/?days=180" \
  -H "Authorization: Bearer {tu_token_de_acceso}"
```

## 🗄️ Estructura de la Base de Datos

### Modelos Principales

- **User**: Usuario con roles (atleta/admin) y preferencias
- **Exercise**: Ejercicios globales y personalizados
- **ExerciseCategory**: Categorías (Fuerza, Cardio, etc.)
- **MuscleGroup**: Grupos musculares
- **WorkoutSession**: Sesión de entrenamiento
- **ExerciseLog**: Ejercicio dentro de una sesión
- **SetLog**: Serie individual con reps/peso/distancia
- **PersonalRecord**: Récords personales automáticos

## 🧪 Ejecutar Pruebas

```bash
python manage.py test api
```

## 🔒 Seguridad

- Autenticación JWT con tokens de acceso y refresco
- Permisos basados en roles
- Validación de contraseñas robustas
- CORS configurado para desarrollo/producción
- Usuarios solo pueden acceder a sus propios datos

## 📊 Cálculos Automáticos

### Volumen de Entrenamiento
```
Volumen = Series × Repeticiones × Peso
```

### 1RM Estimado (Fórmula de Epley)
```
1RM = Peso × (1 + Repeticiones/30)
```

### Detección de Récords Personales
La API detecta automáticamente:
- Peso máximo
- Repeticiones máximas
- Volumen máximo
- 1RM estimado máximo
- Mejor tiempo (cardio)

## 🚀 Despliegue en Producción

### Configuraciones recomendadas:

1. Cambiar `DEBUG=False`
2. Configurar `SECRET_KEY` único y seguro
3. Usar PostgreSQL
4. Configurar CORS para tu dominio
5. Usar servidor WSGI (Gunicorn)
6. Configurar servidor web (Nginx)
7. Habilitar HTTPS

## 🤝 Contribuir

1. Fork el proyecto
2. Crea tu rama de feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es privado y está bajo desarrollo académico.

## 👥 Roles y Permisos

### Atleta
- ✅ CRUD de sus propias sesiones
- ✅ Ver ejercicios globales
- ✅ Crear ejercicios personalizados
- ✅ Ver su dashboard y estadísticas
- ❌ No puede modificar catálogos globales

### Administrador
- ✅ Acceso completo al sistema
- ✅ Gestionar catálogos (ejercicios, categorías, grupos musculares)
- ✅ Ver datos de todos los usuarios
- ✅ Panel de administración Django

## 📞 Soporte

Para preguntas o problemas, contacta al equipo de desarrollo.

---

**WorkoutMetrics** - Transforma tus datos de entrenamiento en resultados


# 📮 Guía Completa de Solicitudes POST - WorkoutMetrics API

## 🎯 ¿Qué es una Solicitud POST?

**POST** se usa para **crear nuevos recursos** en el servidor. En WorkoutMetrics, usarás POST para:
- ✅ Registrar nuevos usuarios
- ✅ Crear ejercicios personalizados
- ✅ Registrar sesiones de entrenamiento
- ✅ Iniciar sesión y obtener tokens

---

## 📱 MÉTODO 1: POSTMAN (Recomendado)

### **Instalación**
1. Descarga Postman: https://www.postman.com/downloads/
2. Instala y abre la aplicación
3. Crea una cuenta (gratis) o continúa sin registro

---

## 🔥 Ejemplo 1: POST - Registrar Usuario (Sin autenticación)

### **Paso 1: Crear Nueva Request**
1. Click en **"New"** → **"HTTP Request"**
2. O usa el atajo: `Ctrl + N`

### **Paso 2: Configurar la Solicitud**
- **Método:** Cambia de `GET` a `POST` (dropdown a la izquierda)
- **URL:** `http://localhost:8000/api/auth/register/`

### **Paso 3: Configurar Headers**
1. Click en la pestaña **"Headers"**
2. Agrega:
   - Key: `Content-Type`
   - Value: `application/json`

### **Paso 4: Configurar Body**
1. Click en la pestaña **"Body"**
2. Selecciona **"raw"** (radio button)
3. En el dropdown de la derecha, selecciona **"JSON"**
4. Pega este JSON:

```json
{
    "username": "atleta1",
    "email": "atleta1@example.com",
    "password": "Password123!",
    "password2": "Password123!",
    "first_name": "Juan",
    "last_name": "Pérez",
    "preferred_unit": "kg"
}
```

### **Paso 5: Enviar Request**
1. Click en el botón azul **"Send"**
2. Espera la respuesta abajo

### **✅ Respuesta Esperada (201 Created)**
```json
{
    "id": 2,
    "username": "atleta1",
    "email": "atleta1@example.com",
    "first_name": "Juan",
    "last_name": "Pérez",
    "role": "athlete",
    "preferred_unit": "kg",
    "created_at": "2024-01-30T10:00:00Z",
    "updated_at": "2024-01-30T10:00:00Z"
}
```

---

## 🔐 Ejemplo 2: POST - Login y Obtener Token

### **Configuración en Postman**
- **Método:** `POST`
- **URL:** `http://localhost:8000/api/auth/login/`

### **Headers**
```
Content-Type: application/json
```

### **Body (raw - JSON)**
```json
{
    "username": "admin",
    "password": "admin123"
}
```

### **✅ Respuesta (200 OK)**
```json
{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### **⚠️ IMPORTANTE: Guarda el Token**
1. Copia el valor de `"access"` (sin las comillas)
2. Lo necesitarás para las siguientes solicitudes

---

## 🏋️ Ejemplo 3: POST - Crear Ejercicio Personalizado (Requiere autenticación)

### **Configuración en Postman**
- **Método:** `POST`
- **URL:** `http://localhost:8000/api/exercises/`

### **Headers**
```
Content-Type: application/json
Authorization: Bearer TU_TOKEN_AQUI
```

**📝 Cómo agregar el token:**
1. Ve a la pestaña **"Headers"**
2. Agrega:
   - Key: `Authorization`
   - Value: `Bearer eyJ0eXAiOiJKV1QiLCJh...` (pega tu token después de "Bearer ")
   - **¡Importante!** Debe haber un espacio entre "Bearer" y el token

### **Body (raw - JSON)**
```json
{
    "name": "Press Inclinado con Mancuernas",
    "description": "Ejercicio para pecho superior",
    "category": 1,
    "muscle_group_ids": [1]
}
```

### **✅ Respuesta (201 Created)**
```json
{
    "id": 16,
    "name": "Press Inclinado con Mancuernas",
    "description": "Ejercicio para pecho superior",
    "category": 1,
    "category_name": "Fuerza",
    "muscle_groups": [
        {
            "id": 1,
            "name": "Pecho",
            "description": "Músculos pectorales"
        }
    ],
    "is_global": false,
    "created_by": 2,
    "created_by_username": "atleta1",
    "created_at": "2024-01-30T10:15:00Z"
}
```

---

## 💪 Ejemplo 4: POST - Crear Sesión de Entrenamiento (Complejo)

### **Configuración en Postman**
- **Método:** `POST`
- **URL:** `http://localhost:8000/api/workouts/`

### **Headers**
```
Content-Type: application/json
Authorization: Bearer TU_TOKEN_AQUI
```

### **Body (raw - JSON)**
```json
{
    "date": "2024-01-30",
    "title": "Día de Pecho y Tríceps",
    "notes": "Excelente sesión, nuevos PRs!",
    "duration_minutes": 75,
    "exercise_logs": [
        {
            "exercise": 1,
            "order": 1,
            "notes": "Buen peso en todas las series",
            "sets": [
                {
                    "set_number": 1,
                    "reps": 10,
                    "weight": 100.00
                },
                {
                    "set_number": 2,
                    "reps": 8,
                    "weight": 110.00
                },
                {
                    "set_number": 3,
                    "reps": 6,
                    "weight": 120.00
                }
            ]
        },
        {
            "exercise": 2,
            "order": 2,
            "notes": "Sentadilla profunda",
            "sets": [
                {
                    "set_number": 1,
                    "reps": 12,
                    "weight": 80.00
                },
                {
                    "set_number": 2,
                    "reps": 10,
                    "weight": 90.00
                },
                {
                    "set_number": 3,
                    "reps": 8,
                    "weight": 100.00
                }
            ]
        }
    ]
}
```

### **✅ Respuesta (201 Created)**
```json
{
    "id": 1,
    "date": "2024-01-30",
    "title": "Día de Pecho y Tríceps",
    "notes": "Excelente sesión, nuevos PRs!",
    "duration_minutes": 75,
    "total_volume": 6600.00,
    "exercise_logs": [
        {
            "id": 1,
            "exercise": 1,
            "exercise_name": "Press de Banca",
            "exercise_category": "Fuerza",
            "order": 1,
            "sets": [...],
            "volume": 2880.00,
            "estimated_1rm": 128.00,
            "notes": "Buen peso en todas las series"
        },
        {
            "id": 2,
            "exercise": 2,
            "exercise_name": "Sentadilla",
            "exercise_category": "Fuerza",
            "order": 2,
            "sets": [...],
            "volume": 2720.00,
            "estimated_1rm": 106.67,
            "notes": "Sentadilla profunda"
        }
    ],
    "created_at": "2024-01-30T10:20:00Z",
    "updated_at": "2024-01-30T10:20:00Z"
}
```

**🎉 ¡La API automáticamente:**
- ✅ Calculó el volumen total: 6600 kg
- ✅ Calculó el volumen por ejercicio
- ✅ Estimó el 1RM de cada ejercicio
- ✅ Detectó y guardó récords personales (si los hay)

---

## 📁 Ejemplo 5: POST - Crear Categoría (Solo Admin)

### **Configuración en Postman**
- **Método:** `POST`
- **URL:** `http://localhost:8000/api/categories/`

### **Headers**
```
Content-Type: application/json
Authorization: Bearer TOKEN_DE_ADMIN
```

### **Body (raw - JSON)**
```json
{
    "name": "Yoga",
    "description": "Ejercicios de flexibilidad y equilibrio"
}
```

---

## 🔧 MÉTODO 2: POWERSHELL

### **Ejemplo 1: Registrar Usuario**
```powershell
$body = @{
    username = "atleta2"
    email = "atleta2@example.com"
    password = "Password123!"
    password2 = "Password123!"
    first_name = "María"
    last_name = "García"
    preferred_unit = "kg"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/auth/register/" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

### **Ejemplo 2: Login**
```powershell
$loginBody = @{
    username = "admin"
    password = "admin123"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/api/auth/login/" `
    -Method POST `
    -Body $loginBody `
    -ContentType "application/json"

$token = $response.access
Write-Host "Token: $token"
```

### **Ejemplo 3: Crear Ejercicio con Token**
```powershell
$headers = @{
    Authorization = "Bearer $token"
}

$exerciseBody = @{
    name = "Dominadas"
    description = "Pull-ups clásicos"
    category = 3
    muscle_group_ids = @(2)
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/exercises/" `
    -Method POST `
    -Headers $headers `
    -Body $exerciseBody `
    -ContentType "application/json"
```

### **Ejemplo 4: Crear Sesión de Entrenamiento**
```powershell
$workoutBody = @{
    date = "2024-01-30"
    title = "Entrenamiento de Espalda"
    duration_minutes = 60
    exercise_logs = @(
        @{
            exercise = 1
            order = 1
            notes = "Buena forma"
            sets = @(
                @{ set_number = 1; reps = 10; weight = 80 },
                @{ set_number = 2; reps = 8; weight = 90 },
                @{ set_number = 3; reps = 6; weight = 100 }
            )
        }
    )
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://localhost:8000/api/workouts/" `
    -Method POST `
    -Headers $headers `
    -Body $workoutBody `
    -ContentType "application/json"
```

---

## 🌐 MÉTODO 3: CURL (Línea de Comandos)

### **Ejemplo 1: Registrar Usuario**
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "atleta3",
    "email": "atleta3@example.com",
    "password": "Password123!",
    "password2": "Password123!",
    "first_name": "Carlos",
    "last_name": "López",
    "preferred_unit": "lbs"
  }'
```

### **Ejemplo 2: Login**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

### **Ejemplo 3: Crear Ejercicio (con token)**
```bash
curl -X POST http://localhost:8000/api/exercises/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TU_TOKEN_AQUI" \
  -d '{
    "name": "Peso Muerto Rumano",
    "description": "Variante de peso muerto",
    "category": 1,
    "muscle_group_ids": [3]
  }'
```

---

## 🎨 MÉTODO 4: THUNDER CLIENT (VS Code Extension)

### **Instalación**
1. Abre VS Code
2. Ve a Extensions (Ctrl + Shift + X)
3. Busca "Thunder Client"
4. Click en "Install"

### **Uso**
1. Click en el icono de Thunder Client en la barra lateral
2. Click en "New Request"
3. Configura igual que en Postman:
   - Método: POST
   - URL: tu endpoint
   - Headers: Content-Type y Authorization
   - Body: selecciona JSON y pega el contenido

---

## 🔥 MÉTODO 5: INSOMNIA

### **Instalación**
1. Descarga: https://insomnia.rest/download
2. Instala y abre

### **Uso**
1. Click en "+" para nueva request
2. Selecciona "POST" del dropdown
3. Ingresa la URL
4. Click en "Body" → "JSON"
5. Pega tu JSON
6. Agrega Headers si es necesario
7. Click en "Send"

---

## 🎯 MÉTODO 6: SWAGGER UI (Incluido en la API)

### **La forma más fácil!**

1. **Abre el navegador**: `http://localhost:8000/api/docs/`

2. **Encuentra el endpoint** que quieres probar (ejemplo: `/api/auth/register/`)

3. **Click en el endpoint** para expandirlo

4. **Click en "Try it out"** (botón azul)

5. **Edita el JSON** en el campo "Request body"

6. **Click en "Execute"** (botón azul grande)

7. **Ve la respuesta** abajo con el código de estado

**✅ Ventajas de Swagger:**
- No necesitas instalar nada
- Interfaz interactiva
- Documentación incluida
- Muestra ejemplos automáticamente
- Maneja la autenticación fácilmente

---

## 🔐 Cómo Manejar Autenticación en Postman

### **Método 1: Headers Manuales**
```
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

### **Método 2: Variables de Entorno (Recomendado)**

1. **Crear Variable:**
   - Click en el ícono de "Environment" (esquina superior derecha)
   - Click en "Globals" o crea un nuevo environment
   - Agrega variable: `token` con el valor de tu access token

2. **Usar Variable:**
   - En Headers, usa: `Bearer {{token}}`
   - Postman reemplazará automáticamente

3. **Script Automático** (Avanzado):
   En la pestaña "Tests" del request de login, agrega:
   ```javascript
   var jsonData = pm.response.json();
   pm.globals.set("token", jsonData.access);
   ```
   Esto guardará automáticamente el token después del login.

---

## ❌ Errores Comunes y Soluciones

### **Error 1: 401 Unauthorized**
```json
{
    "detail": "Las credenciales de autenticación no se proveyeron."
}
```
**Solución:** Agrega el header `Authorization: Bearer TOKEN`

---

### **Error 2: 400 Bad Request**
```json
{
    "password": ["Las contraseñas no coinciden."]
}
```
**Solución:** Verifica que `password` y `password2` sean iguales

---

### **Error 3: 403 Forbidden**
```json
{
    "detail": "No tiene permiso para realizar esta acción."
}
```
**Solución:** Este endpoint requiere rol de admin

---

### **Error 4: Content-Type incorrecto**
```
UnsupportedMediaType
```
**Solución:** Agrega el header `Content-Type: application/json`

---

## 📋 Checklist de Solicitud POST Exitosa

Antes de enviar, verifica:

- [ ] ✅ Método cambiado a **POST**
- [ ] ✅ URL correcta con puerto 8000
- [ ] ✅ Header `Content-Type: application/json` agregado
- [ ] ✅ Header `Authorization: Bearer TOKEN` (si requiere autenticación)
- [ ] ✅ Body en formato **JSON** válido
- [ ] ✅ Todos los campos requeridos incluidos
- [ ] ✅ Servidor corriendo en localhost:8000

---

## 🎯 Flujo Completo de Prueba

### **1. Registrar Usuario**
```
POST /api/auth/register/
→ Obtén ID de usuario
```

### **2. Iniciar Sesión**
```
POST /api/auth/login/
→ Obtén token de acceso
```

### **3. Crear Ejercicio**
```
POST /api/exercises/
Headers: Authorization: Bearer TOKEN
→ Obtén ID del ejercicio
```

### **4. Crear Sesión**
```
POST /api/workouts/
Headers: Authorization: Bearer TOKEN
Body: incluye el ID del ejercicio
→ La API calcula automáticamente métricas
```

### **5. Ver Dashboard**
```
GET /api/dashboard/
Headers: Authorization: Bearer TOKEN
→ Ve tus estadísticas
```

---

## 🔥 Script Completo de PowerShell para Probar TODO

```powershell
Write-Host "🚀 Prueba Completa de la API WorkoutMetrics`n" -ForegroundColor Cyan

# 1. Registrar Usuario
Write-Host "1️⃣ Registrando usuario..." -ForegroundColor Yellow
$registerBody = @{
    username = "test_user_$(Get-Random)"
    email = "test$(Get-Random)@example.com"
    password = "Password123!"
    password2 = "Password123!"
    first_name = "Test"
    last_name = "User"
    preferred_unit = "kg"
} | ConvertTo-Json

try {
    $user = Invoke-RestMethod -Uri "http://localhost:8000/api/auth/register/" `
        -Method POST -Body $registerBody -ContentType "application/json"
    Write-Host "✅ Usuario registrado: $($user.username)" -ForegroundColor Green
} catch {
    Write-Host "❌ Error al registrar usuario" -ForegroundColor Red
    exit
}

# 2. Login
Write-Host "`n2️⃣ Iniciando sesión..." -ForegroundColor Yellow
$loginBody = @{
    username = $user.username
    password = "Password123!"
} | ConvertTo-Json

$loginResponse = Invoke-RestMethod -Uri "http://localhost:8000/api/auth/login/" `
    -Method POST -Body $loginBody -ContentType "application/json"
$token = $loginResponse.access
$headers = @{Authorization = "Bearer $token"}
Write-Host "✅ Token obtenido!" -ForegroundColor Green

# 3. Crear Ejercicio
Write-Host "`n3️⃣ Creando ejercicio personalizado..." -ForegroundColor Yellow
$exerciseBody = @{
    name = "Mi Ejercicio $(Get-Random)"
    description = "Ejercicio de prueba"
    category = 1
} | ConvertTo-Json

$exercise = Invoke-RestMethod -Uri "http://localhost:8000/api/exercises/" `
    -Method POST -Headers $headers -Body $exerciseBody -ContentType "application/json"
Write-Host "✅ Ejercicio creado: $($exercise.name)" -ForegroundColor Green

# 4. Crear Sesión
Write-Host "`n4️⃣ Creando sesión de entrenamiento..." -ForegroundColor Yellow
$workoutBody = @{
    date = (Get-Date).ToString("yyyy-MM-dd")
    title = "Sesión de Prueba"
    duration_minutes = 60
    exercise_logs = @(
        @{
            exercise = $exercise.id
            order = 1
            notes = "Primera serie"
            sets = @(
                @{ set_number = 1; reps = 10; weight = 100 },
                @{ set_number = 2; reps = 8; weight = 110 },
                @{ set_number = 3; reps = 6; weight = 120 }
            )
        }
    )
} | ConvertTo-Json -Depth 10

$workout = Invoke-RestMethod -Uri "http://localhost:8000/api/workouts/" `
    -Method POST -Headers $headers -Body $workoutBody -ContentType "application/json"
Write-Host "✅ Sesión creada! Volumen total: $($workout.total_volume) kg" -ForegroundColor Green

# 5. Ver Dashboard
Write-Host "`n5️⃣ Obteniendo dashboard..." -ForegroundColor Yellow
$dashboard = Invoke-RestMethod -Uri "http://localhost:8000/api/dashboard/?days=30" `
    -Method GET -Headers $headers
Write-Host "✅ Dashboard obtenido!" -ForegroundColor Green
Write-Host "   - Sesiones totales: $($dashboard.total_sessions)" -ForegroundColor Cyan
Write-Host "   - Volumen total: $($dashboard.total_volume) kg" -ForegroundColor Cyan

Write-Host "`n🎉 ¡Prueba completada exitosamente!" -ForegroundColor Green
```

---

## 📚 Recursos Adicionales

- **Documentación Swagger:** http://localhost:8000/api/docs/
- **Colección de Postman:** Importa los ejemplos de este archivo
- **Admin Panel:** http://localhost:8000/admin/

---

**✅ ¡Ahora estás listo para hacer solicitudes POST a la API!** 🚀


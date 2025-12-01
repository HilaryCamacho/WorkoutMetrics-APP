# 📮 Guía de Prueba con Postman - WorkoutMetrics API

## 🚀 Servidor Iniciado

✅ El servidor está corriendo en: `http://localhost:8000`
✅ Documentación Swagger: `http://localhost:8000/api/docs/`

---

## 📝 Ejemplos de Solicitudes GET

### **1. Registrar un Usuario (POST - No requiere autenticación)**

**URL:** `http://localhost:8000/api/auth/register/`  
**Método:** `POST`  
**Headers:**
```
Content-Type: application/json
```

**Body (JSON):**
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

**Respuesta Esperada:** `201 Created`
```json
{
    "id": 2,
    "username": "atleta1",
    "email": "atleta1@example.com",
    "first_name": "Juan",
    "last_name": "Pérez",
    "preferred_unit": "kg"
}
```

---

### **2. Iniciar Sesión (POST - No requiere autenticación)**

**URL:** `http://localhost:8000/api/auth/login/`  
**Método:** `POST`  
**Headers:**
```
Content-Type: application/json
```

**Body (JSON):**
```json
{
    "username": "admin",
    "password": "admin123"
}
```

**Respuesta Esperada:** `200 OK`
```json
{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

⚠️ **IMPORTANTE:** Copia el valor de `access`, lo necesitarás para todas las demás solicitudes.

---

### **3. Obtener Perfil de Usuario (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/profile/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
Content-Type: application/json
```

**Respuesta Esperada:** `200 OK`
```json
{
    "id": 1,
    "username": "admin",
    "email": "admin@workoutmetrics.com",
    "first_name": "Admin",
    "last_name": "WorkoutMetrics",
    "role": "admin",
    "preferred_unit": "kg",
    "created_at": "2024-01-29T10:00:00Z",
    "updated_at": "2024-01-29T10:00:00Z"
}
```

---

### **4. Listar Categorías de Ejercicios (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/categories/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
Content-Type: application/json
```

**Respuesta Esperada:** `200 OK`
```json
[
    {
        "id": 1,
        "name": "Fuerza",
        "description": "Ejercicios con peso y resistencia",
        "created_at": "2024-01-29T10:00:00Z"
    },
    {
        "id": 2,
        "name": "Cardio",
        "description": "Ejercicios cardiovasculares",
        "created_at": "2024-01-29T10:00:00Z"
    }
]
```

---

### **5. Listar Grupos Musculares (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/muscle-groups/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
```

**Respuesta Esperada:** `200 OK`
```json
[
    {
        "id": 1,
        "name": "Pecho",
        "description": "Músculos pectorales",
        "created_at": "2024-01-29T10:00:00Z"
    }
]
```

---

### **6. Listar Ejercicios (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/exercises/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
```

**Respuesta Esperada:** `200 OK`
```json
{
    "count": 10,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Press de Banca",
            "description": "Ejercicio básico para pecho",
            "category": 1,
            "category_name": "Fuerza",
            "muscle_groups": [
                {
                    "id": 1,
                    "name": "Pecho",
                    "description": "Músculos pectorales"
                }
            ],
            "is_global": true,
            "created_by": null,
            "created_by_username": null
        }
    ]
}
```

---

### **7. Listar Solo Ejercicios Globales (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/exercises/global_exercises/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
```

---

### **8. Listar Mis Ejercicios Personalizados (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/exercises/my_exercises/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
```

---

### **9. Obtener Dashboard con Estadísticas (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/dashboard/?days=90`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
```

**Respuesta Esperada:** `200 OK`
```json
{
    "total_sessions": 0,
    "message": "No hay sesiones registradas en este período"
}
```

---

### **10. Listar Sesiones de Entrenamiento (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/workouts/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
```

**Respuesta Esperada:** `200 OK`
```json
{
    "count": 0,
    "next": null,
    "previous": null,
    "results": []
}
```

---

### **11. Listar Récords Personales (GET - Requiere autenticación)**

**URL:** `http://localhost:8000/api/records/`  
**Método:** `GET`  
**Headers:**
```
Authorization: Bearer TU_TOKEN_DE_ACCESS_AQUI
```

---

## 🔧 Configuración en Postman

### **Paso 1: Crear una nueva Request**
1. Abre Postman
2. Click en "New" → "HTTP Request"
3. Ingresa la URL del endpoint

### **Paso 2: Configurar Headers**
1. Ve a la pestaña "Headers"
2. Agrega:
   - Key: `Content-Type` → Value: `application/json`
   - Key: `Authorization` → Value: `Bearer TU_TOKEN`

### **Paso 3: Para POST, agregar Body**
1. Ve a la pestaña "Body"
2. Selecciona "raw"
3. Selecciona "JSON" en el dropdown
4. Pega el JSON de ejemplo

### **Paso 4: Send**
1. Click en "Send"
2. Ve la respuesta abajo

---

## 📊 Comandos PowerShell para Pruebas Rápidas

### **1. Registrar Usuario**
```powershell
$body = @{
    username = "atleta1"
    email = "atleta1@example.com"
    password = "Password123!"
    password2 = "Password123!"
    first_name = "Juan"
    last_name = "Pérez"
    preferred_unit = "kg"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/auth/register/" -Method POST -Body $body -ContentType "application/json"
```

### **2. Iniciar Sesión y Obtener Token**
```powershell
$body = @{
    username = "admin"
    password = "admin123"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/api/auth/login/" -Method POST -Body $body -ContentType "application/json"
$token = $response.access
Write-Host "Token: $token"
```

### **3. Obtener Perfil (con token)**
```powershell
$headers = @{
    Authorization = "Bearer $token"
}

Invoke-RestMethod -Uri "http://localhost:8000/api/profile/" -Method GET -Headers $headers -ContentType "application/json"
```

### **4. Listar Categorías**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/categories/" -Method GET -Headers $headers -ContentType "application/json"
```

### **5. Listar Ejercicios**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/exercises/" -Method GET -Headers $headers -ContentType "application/json"
```

---

## 🌐 Alternativas a Postman

### **1. Thunder Client (Extensión de VS Code)**
- Instalar desde VS Code Extensions
- Interfaz similar a Postman
- Más ligero y rápido

### **2. Insomnia**
- Descargar de: https://insomnia.rest/
- Interfaz limpia y moderna
- Gratuito y open source

### **3. cURL (Línea de comandos)**
```bash
# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# Get Profile (reemplaza TOKEN)
curl -X GET http://localhost:8000/api/profile/ \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json"
```

### **4. Swagger UI (Ya incluido)**
- Abre: `http://localhost:8000/api/docs/`
- Interfaz interactiva
- Puedes probar todos los endpoints
- Incluye documentación automática

---

## ✅ Checklist de Pruebas

- [ ] ✅ Servidor iniciado en http://localhost:8000
- [ ] ✅ Documentación accesible en /api/docs/
- [ ] Registrar un nuevo usuario
- [ ] Iniciar sesión y obtener token
- [ ] Obtener perfil de usuario
- [ ] Listar categorías
- [ ] Listar grupos musculares
- [ ] Listar ejercicios
- [ ] Crear un ejercicio personalizado
- [ ] Crear una sesión de entrenamiento
- [ ] Ver dashboard de estadísticas
- [ ] Ver récords personales

---

## 🎯 Próximos Pasos

1. **Usa Swagger UI** (`http://localhost:8000/api/docs/`) para explorar todos los endpoints
2. **Crea datos de prueba** usando POST requests
3. **Prueba el dashboard** después de crear algunas sesiones
4. **Integra con React** usando los mismos endpoints

---

**🏋️ La API está completamente funcional y lista para pruebas! 🏋️**



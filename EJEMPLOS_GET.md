#Demostración Completa de Solicitudes GET con la API

##SERVIDOR CORRIENDO EN: http://localhost:8000

---

##Ejemplos de Solicitudes GET Ejecutadas

### **1. LOGIN - Obtener Token JWT**

**PowerShell:**
```powershell
$body = '{"username":"admin","password":"admin123"}'
$response = Invoke-RestMethod -Uri "http://localhost:8000/api/auth/login/" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"

$token = $response.access
Write-Host "Token obtenido: $($token.Substring(0,50))..."
```

**Postman:**
- **URL:** `POST http://localhost:8000/api/auth/login/`
- **Body (JSON):**
```json
{
    "username": "admin",
    "password": "admin123"
}
```
- **Respuesta:** Token JWT en formato `{"access": "...", "refresh": "..."}`

---

### **2. GET - Perfil de Usuario (Autenticado)**

**PowerShell:**
```powershell
$headers = @{
    Authorization = "Bearer $token"
}

Invoke-RestMethod -Uri "http://localhost:8000/api/profile/" `
    -Method GET `
    -Headers $headers `
    -ContentType "application/json"
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/profile/`
- **Headers:**
  - `Authorization: Bearer TU_TOKEN_AQUI`
  - `Content-Type: application/json`

**Respuesta Esperada:**
```json
{
    "id": 1,
    "username": "admin",
    "email": "admin@workoutmetrics.com",
    "first_name": "Admin",
    "last_name": "WorkoutMetrics",
    "role": "admin",
    "preferred_unit": "kg"
}
```

---

### **3. GET - Listar Categorías de Ejercicios**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/categories/" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/categories/`
- **Headers:** `Authorization: Bearer TOKEN`

**Respuesta Esperada:**
```json
[
    {
        "id": 1,
        "name": "Fuerza",
        "description": "Ejercicios con peso y resistencia",
        "created_at": "2024-01-29T10:00:00Z"
    }
]
```

---

### **4. GET - Listar Ejercicios (con paginación)**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/exercises/" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/exercises/`
- **Headers:** `Authorization: Bearer TOKEN`

**Respuesta Esperada:**
```json
{
    "count": 15,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Press de Banca",
            "description": "Ejercicio básico para pecho",
            "category": 1,
            "category_name": "Fuerza",
            "muscle_groups": [...],
            "is_global": true
        }
    ]
}
```

---

### **5. GET - Dashboard con Estadísticas**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/dashboard/?days=90" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/dashboard/?days=90`
- **Headers:** `Authorization: Bearer TOKEN`
- **Query Params:** `days=90`

**Respuesta Esperada:**
```json
{
    "total_sessions": 25,
    "total_volume": 125000.00,
    "total_exercises": 75,
    "total_sets": 300,
    "average_volume_per_session": 5000.00,
    "most_trained_exercise": "Press de Banca",
    "personal_records_count": 12
}
```

---

### **6. GET - Listar Sesiones de Entrenamiento**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/workouts/" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/workouts/`
- **Headers:** `Authorization: Bearer TOKEN`

---

### **7. GET - Obtener una Sesión Específica**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/workouts/1/" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/workouts/1/`
- **Headers:** `Authorization: Bearer TOKEN`

**Respuesta Esperada:**
```json
{
    "id": 1,
    "date": "2024-01-29",
    "title": "Día de Pecho",
    "notes": "Excelente sesión",
    "duration_minutes": 60,
    "total_volume": 3600.00,
    "exercise_logs": [
        {
            "id": 1,
            "exercise_name": "Press de Banca",
            "sets": [
                {
                    "set_number": 1,
                    "reps": 10,
                    "weight": 100.00
                }
            ],
            "volume": 3000.00,
            "estimated_1rm": 133.33
        }
    ]
}
```

---

### **8. GET - Progreso de un Ejercicio**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/progress/1/?days=180" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/progress/1/?days=180`
- **Headers:** `Authorization: Bearer TOKEN`
- **Query Params:** `days=180`

**Respuesta Esperada:**
```json
{
    "exercise_name": "Press de Banca",
    "exercise_id": 1,
    "progress": [
        {
            "date": "2024-01-01",
            "max_weight": 100.00,
            "total_volume": 3000.00,
            "total_sets": 3,
            "total_reps": 24,
            "estimated_1rm": 110.50
        },
        {
            "date": "2024-01-15",
            "max_weight": 110.00,
            "total_volume": 3300.00,
            "total_sets": 3,
            "total_reps": 24,
            "estimated_1rm": 121.00
        }
    ]
}
```

---

### **9. GET - Récords Personales**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/records/" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/records/`
- **Headers:** `Authorization: Bearer TOKEN`

**Respuesta Esperada:**
```json
[
    {
        "id": 1,
        "exercise": 1,
        "exercise_name": "Press de Banca",
        "record_type": "max_weight",
        "record_type_display": "Peso Máximo",
        "value": 120.00,
        "achieved_date": "2024-01-15",
        "notes": ""
    }
]
```

---

### **10. GET - Récords de un Ejercicio Específico**

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/records/by_exercise/?exercise_id=1" `
    -Method GET `
    -Headers $headers
```

**Postman:**
- **URL:** `GET http://localhost:8000/api/records/by_exercise/?exercise_id=1`
- **Headers:** `Authorization: Bearer TOKEN`
- **Query Params:** `exercise_id=1`

---

## 🔥 Script Completo de PowerShell para Pruebas

```powershell
# 1. Login y obtener token
Write-Host "`n🔐 1. Obteniendo token...`n"
$body = '{"username":"admin","password":"admin123"}'
$response = Invoke-RestMethod -Uri "http://localhost:8000/api/auth/login/" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"

$token = $response.access
$headers = @{Authorization = "Bearer $token"}
Write-Host "✅ Token obtenido exitosamente!`n"

# 2. GET - Perfil
Write-Host "👤 2. Obteniendo perfil de usuario...`n"
$userProfile = Invoke-RestMethod -Uri "http://localhost:8000/api/profile/" `
    -Method GET `
    -Headers $headers
$userProfile | ConvertTo-Json
Write-Host "`n"

# 3. GET - Categorías
Write-Host "📁 3. Listando categorías...`n"
$categories = Invoke-RestMethod -Uri "http://localhost:8000/api/categories/" `
    -Method GET `
    -Headers $headers
$categories | ConvertTo-Json
Write-Host "`n"

# 4. GET - Ejercicios
Write-Host "🏋️ 4. Listando ejercicios...`n"
$exercises = Invoke-RestMethod -Uri "http://localhost:8000/api/exercises/" `
    -Method GET `
    -Headers $headers
Write-Host "Total de ejercicios: $($exercises.count)`n"

# 5. GET - Dashboard
Write-Host "📊 5. Obteniendo dashboard...`n"
$dashboard = Invoke-RestMethod -Uri "http://localhost:8000/api/dashboard/?days=90" `
    -Method GET `
    -Headers $headers
$dashboard | ConvertTo-Json
Write-Host "`n"

# 6. GET - Sesiones de entrenamiento
Write-Host "💪 6. Listando sesiones de entrenamiento...`n"
$workouts = Invoke-RestMethod -Uri "http://localhost:8000/api/workouts/" `
    -Method GET `
    -Headers $headers
Write-Host "Total de sesiones: $($workouts.count)`n"

Write-Host "✅ ¡Todas las solicitudes GET completadas exitosamente!`n"
```

---

#miRLs Importantes

- **Servidor:** http://localhost:8000
- **Documentación Swagger:** http://localhost:8000/api/docs/
- **Admin Panel:** http://localhost:8000/admin/

---

##Estados HTTP

- **200 OK:** Solicitud exitosa
- **201 Created:** Recurso creado exitosamente
- **401 Unauthorized:** Token faltante o inválido
- **403 Forbidden:** No tienes permisos
- **404 Not Found:** Recurso no encontrado

---

**✅ La API está funcionando correctamente y respondiendo a solicitudes GET!**


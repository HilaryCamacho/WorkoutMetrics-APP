# Script de instalación y configuración para Windows PowerShell

Write-Host "🏋️ WorkoutMetrics - Instalación y Configuración" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
Write-Host "1️⃣ Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version
    Write-Host "   ✅ $pythonVersion encontrado" -ForegroundColor Green
} catch {
    Write-Host "   ❌ Python no encontrado. Por favor instala Python 3.8 o superior" -ForegroundColor Red
    exit 1
}

# Crear entorno virtual
Write-Host ""
Write-Host "2️⃣ Creando entorno virtual..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "   ℹ️ Entorno virtual ya existe" -ForegroundColor Blue
} else {
    python -m venv venv
    Write-Host "   ✅ Entorno virtual creado" -ForegroundColor Green
}

# Activar entorno virtual
Write-Host ""
Write-Host "3️⃣ Activando entorno virtual..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"
Write-Host "   ✅ Entorno virtual activado" -ForegroundColor Green

# Instalar dependencias
Write-Host ""
Write-Host "4️⃣ Instalando dependencias..." -ForegroundColor Yellow
pip install -r requirements.txt
Write-Host "   ✅ Dependencias instaladas" -ForegroundColor Green

# Crear migraciones
Write-Host ""
Write-Host "5️⃣ Creando migraciones de base de datos..." -ForegroundColor Yellow
python manage.py makemigrations
Write-Host "   ✅ Migraciones creadas" -ForegroundColor Green

# Ejecutar migraciones
Write-Host ""
Write-Host "6️⃣ Aplicando migraciones..." -ForegroundColor Yellow
python manage.py migrate
Write-Host "   ✅ Migraciones aplicadas" -ForegroundColor Green

# Cargar datos iniciales
Write-Host ""
Write-Host "7️⃣ Cargando datos iniciales..." -ForegroundColor Yellow
Get-Content api\load_initial_data.py | python manage.py shell
Write-Host "   ✅ Datos iniciales cargados" -ForegroundColor Green

# Mensaje final
Write-Host ""
Write-Host "🎉 ¡Instalación completada exitosamente!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Próximos pasos:" -ForegroundColor Cyan
Write-Host "   1. Ejecutar el servidor: python manage.py runserver" -ForegroundColor White
Write-Host "   2. Abrir la documentación: http://localhost:8000/api/docs/" -ForegroundColor White
Write-Host "   3. Iniciar sesión como admin:" -ForegroundColor White
Write-Host "      Usuario: admin" -ForegroundColor White
Write-Host "      Contraseña: admin123" -ForegroundColor White
Write-Host ""
Write-Host "⚠️  Recuerda cambiar las credenciales en producción!" -ForegroundColor Yellow
Write-Host ""


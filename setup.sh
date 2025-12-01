#!/bin/bash
# Script de instalación para Linux/Mac

echo "🏋️ WorkoutMetrics - Instalación y Configuración"
echo "================================================"
echo ""

# Verificar Python
echo "1️⃣ Verificando Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "   ✅ $PYTHON_VERSION encontrado"
else
    echo "   ❌ Python no encontrado. Por favor instala Python 3.8 o superior"
    exit 1
fi

# Crear entorno virtual
echo ""
echo "2️⃣ Creando entorno virtual..."
if [ -d "venv" ]; then
    echo "   ℹ️ Entorno virtual ya existe"
else
    python3 -m venv venv
    echo "   ✅ Entorno virtual creado"
fi

# Activar entorno virtual
echo ""
echo "3️⃣ Activando entorno virtual..."
source venv/bin/activate
echo "   ✅ Entorno virtual activado"

# Instalar dependencias
echo ""
echo "4️⃣ Instalando dependencias..."
pip install -r requirements.txt
echo "   ✅ Dependencias instaladas"

# Crear migraciones
echo ""
echo "5️⃣ Creando migraciones de base de datos..."
python manage.py makemigrations
echo "   ✅ Migraciones creadas"

# Ejecutar migraciones
echo ""
echo "6️⃣ Aplicando migraciones..."
python manage.py migrate
echo "   ✅ Migraciones aplicadas"

# Cargar datos iniciales
echo ""
echo "7️⃣ Cargando datos iniciales..."
python manage.py shell < api/load_initial_data.py
echo "   ✅ Datos iniciales cargados"

# Mensaje final
echo ""
echo "🎉 ¡Instalación completada exitosamente!"
echo ""
echo "📝 Próximos pasos:"
echo "   1. Ejecutar el servidor: python manage.py runserver"
echo "   2. Abrir la documentación: http://localhost:8000/api/docs/"
echo "   3. Iniciar sesión como admin:"
echo "      Usuario: admin"
echo "      Contraseña: admin123"
echo ""
echo "⚠️  Recuerda cambiar las credenciales en producción!"
echo ""


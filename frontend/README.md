# 💪 WorkoutMetrics - Frontend React

Aplicación web front-end desarrollada con React para consumir la API REST de WorkoutMetrics.

## 🚀 Características

- **Autenticación**: Login y registro de usuarios
- **Dashboard**: Estadísticas y métricas de rendimiento
- **Catálogo de Ejercicios**: Visualización y creación de ejercicios personalizados
- **Gestión de Entrenamientos**: Crear y gestionar sesiones de entrenamiento con series y repeticiones
- **Récords Personales**: Visualización de tus mejores marcas
- **Interfaz Moderna**: UI responsiva y fácil de usar

## 📋 Requisitos Previos

- Node.js 14+ y npm
- Backend de WorkoutMetrics corriendo en http://127.0.0.1:8000

## 🛠️ Instalación

### 1. Navegar a la carpeta frontend

```bash
cd frontend
```

### 2. Instalar dependencias

```bash
npm install
```

### 3. Iniciar la aplicación

```bash
npm start
```

La aplicación se abrirá automáticamente en http://localhost:3000

## 📁 Estructura del Proyecto

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/         # Componentes reutilizables
│   │   ├── Navbar.js
│   │   ├── Modal.js
│   │   └── PrivateRoute.js
│   ├── context/           # Context API
│   │   └── AuthContext.js
│   ├── pages/             # Páginas principales
│   │   ├── Login.js
│   │   ├── Dashboard.js
│   │   ├── Ejercicios.js
│   │   └── Entrenamientos.js
│   ├── services/          # Servicios API
│   │   └── api.js
│   ├── App.js             # Componente principal
│   ├── index.js           # Punto de entrada
│   └── index.css          # Estilos globales
├── package.json
└── README.md
```

## 🔑 Credenciales de Prueba

Si cargaste los datos iniciales en el backend, puedes usar:

- **Usuario**: admin
- **Contraseña**: admin123

O crea tu propia cuenta desde la pantalla de registro.

## 💻 Uso de la Aplicación

### 1. Login/Registro
- Accede a la pantalla inicial
- Inicia sesión con tu cuenta o crea una nueva

### 2. Dashboard
- Visualiza tus estadísticas generales
- Ve tus entrenamientos recientes
- Consulta tus récords personales

### 3. Ejercicios
- Explora el catálogo de ejercicios globales
- Crea tus propios ejercicios personalizados
- Filtra por categoría y tipo
- Busca ejercicios por nombre

### 4. Entrenamientos
- Crea nuevas sesiones de entrenamiento
- Agrega múltiples ejercicios con series y repeticiones
- Visualiza el detalle de cada entrenamiento
- Elimina entrenamientos completados

## 🎨 Personalización

### Cambiar la URL de la API

Edita el archivo `src/services/api.js`:

```javascript
const API_BASE_URL = 'http://tu-servidor:puerto/api';
```

### Cambiar colores y estilos

Edita las variables CSS en `src/index.css`:

```css
:root {
  --primary-color: #2563eb;
  --secondary-color: #64748b;
  /* ... más variables ... */
}
```

## 🔧 Scripts Disponibles

- `npm start` - Inicia el servidor de desarrollo
- `npm run build` - Genera la versión de producción
- `npm test` - Ejecuta los tests
- `npm run eject` - Expone la configuración de webpack (no reversible)

## 📦 Compilación para Producción

```bash
npm run build
```

Esto creará una carpeta `build/` con los archivos optimizados listos para desplegar.

## 🚀 Despliegue

Puedes desplegar la aplicación en:

- **Netlify**: Conecta tu repositorio y despliega automáticamente
- **Vercel**: Soporte nativo para React
- **GitHub Pages**: Ideal para proyectos públicos
- **Servidor propio**: Copia los archivos de `build/` a tu servidor web

### Configuración para producción

Asegúrate de actualizar la URL de la API en `src/services/api.js` con la URL de tu backend en producción.

## 🐛 Solución de Problemas

### Error de CORS

Si recibes errores de CORS, verifica que:
1. El backend esté configurado correctamente (`CORS_ALLOW_ALL_ORIGINS = True`)
2. El backend esté corriendo en http://127.0.0.1:8000
3. No hay conflictos de puertos

### La aplicación no se conecta a la API

1. Verifica que el backend esté corriendo
2. Comprueba la URL en `src/services/api.js`
3. Revisa la consola del navegador para errores

### Errores de autenticación

1. Borra el localStorage del navegador
2. Intenta hacer login de nuevo
3. Verifica que los tokens JWT estén configurados correctamente en el backend

## 📱 Responsive Design

La aplicación está optimizada para:
- 📱 Móviles (320px+)
- 📱 Tablets (768px+)
- 💻 Escritorio (1024px+)

## 🤝 Contribuir

1. Haz fork del proyecto
2. Crea tu rama de feature (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Agrega nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es parte del desarrollo académico de WorkoutMetrics.

## 📞 Soporte

Para preguntas o problemas, contacta al equipo de desarrollo.

---

**WorkoutMetrics Frontend** - Una interfaz moderna para transformar tus datos de entrenamiento en resultados


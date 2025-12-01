from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Permiso personalizado que permite a los usuarios acceder solo a sus propios datos
    o permite a los administradores acceder a todos los datos
    """
    
    def has_object_permission(self, request, view, obj):
        # Los administradores tienen acceso total
        if request.user.role == 'admin':
            return True
        
        # Verificar si el objeto tiene un atributo 'user'
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        # Para ejercicios personalizados
        if hasattr(obj, 'created_by'):
            # Ejercicios globales son accesibles para todos
            if obj.is_global:
                return request.method in permissions.SAFE_METHODS
            # Ejercicios personalizados solo para su creador
            return obj.created_by == request.user
        
        return False


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Permiso que permite lectura a todos pero escritura solo a administradores
    """
    
    def has_permission(self, request, view):
        # Permitir lectura a todos los usuarios autenticados
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Permitir escritura solo a administradores
        return request.user and request.user.role == 'admin'


class IsAdmin(permissions.BasePermission):
    """
    Permiso que solo permite acceso a administradores
    """
    
    def has_permission(self, request, view):
        return request.user and request.user.role == 'admin'


class CanCreateExercise(permissions.BasePermission):
    """
    Permiso para crear ejercicios:
    - Atletas pueden crear ejercicios personalizados
    - Solo administradores pueden crear ejercicios globales
    """
    
    def has_permission(self, request, view):
        if request.method != 'POST':
            return True
        
        # Si se intenta crear un ejercicio global, debe ser admin
        is_global = request.data.get('is_global', False)
        if is_global:
            return request.user.role == 'admin'
        
        # Cualquier usuario autenticado puede crear ejercicios personalizados
        return True


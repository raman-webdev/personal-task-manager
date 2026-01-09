from rest_framework.permissions import BasePermission, SAFE_METHODS

"""
    Custom permission:
    - Admin (is_staff) can access all tasks.
    - Normal users can access only their own tasks.
    - Read-only methods (GET, HEAD, OPTIONS) are allowed for everyone.
"""

class IsAdminOrOwner(BasePermission):
  
  
  def has_permission(self, request, view):
    # Everyone can read (GET, HEAD, OPTIONS)
    if request.method in SAFE_METHODS:
      return True
    
    # For write operations, user must be authenticated
    return request.user and request.user.is_authenticated
  
  
  def has_object_permission(self, request, view, obj):
    
    # Read-only requests are always allowed
    if request.method in SAFE_METHODS:
      return True
    
    # Admin can do anything
    if request.user.is_staff:
      return True
    
    # Only the owner can modify/delete
    return obj.created_by == request.user
  
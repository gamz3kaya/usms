from django.contrib.admin import AdminSite
from django.core.exceptions import PermissionDenied
from django.contrib.auth.views import redirect_to_login


class UsmsAdminSite(AdminSite):
    site_header = 'USMS administration'
    site_title = 'USMS'
    index_title = 'Manage users and courses'

    def login(self, request, extra_context=None):
        """Use the normal USMS login page; other roles get HTTP 403 (NFR-02)."""
        if request.user.is_authenticated and not self.has_permission(request):
            raise PermissionDenied
        return redirect_to_login(request.GET.get('next') or '/admin/')

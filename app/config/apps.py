from django.contrib.admin.apps import AdminConfig


class UsmsAdminConfig(AdminConfig):
    default_site = 'config.admin_site.UsmsAdminSite'

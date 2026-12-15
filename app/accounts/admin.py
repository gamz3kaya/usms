from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth.models import Group

from .models import User

admin.site.unregister(Group)  # USMS uses roles instead of groups


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'email', 'role', 'is_active')
    list_filter = ('role', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'album_number')
    filter_horizontal = ()
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal data', {'fields': ('first_name', 'last_name', 'email', 'album_number')}),
        ('Access', {'fields': ('role', 'is_active')}),
    )
    add_fieldsets = (
        (None, {'fields': ('username', 'first_name', 'last_name', 'email', 'role',
                           'album_number', 'password1', 'password2')}),
    )

    def has_delete_permission(self, request, obj=None):
        return False  # accounts are deactivated, so their history is kept

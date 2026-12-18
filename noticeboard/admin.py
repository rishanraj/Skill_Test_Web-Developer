from django.contrib import admin
from .models import Notice
from .models import Department

admin.site.register(Notice)

# TODO (Q4d): Register Department with prepopulated_fields = {'slug': ('name',)}

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active')
    prepopulated_fields = {'slug': ('name',)}

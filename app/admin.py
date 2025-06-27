from django.contrib import admin
from .models import Program, Enrollment, Visit

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('name', 'age_group')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('father_name', 'mother_name', 'child_gender', 'child_age', 'child_dob', 'phone', 'ip_address', 'user_agent', 'created_at')
    list_filter = ('child_gender', 'child_age', 'created_at')
    search_fields = ('father_name', 'mother_name', 'phone')

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['total_enrollments'] = Enrollment.objects.count()
        extra_context['total_visits'] = Visit.objects.count()
        return super().changelist_view(request, extra_context=extra_context)

@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ('ip_address', 'user_agent', 'created_at')
    list_filter = ('created_at',)
    readonly_fields = ('ip_address', 'user_agent', 'created_at')
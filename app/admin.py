from django.contrib import admin
from django.utils.html import format_html
from .models import Enrollment, Program

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        'display_names', 
        'child_info', 
        'contact_info', 
        'program_link', 
        'ip_address', 
        'created_at'
    )
    list_filter = ('program', 'child_gender', 'created_at')
    search_fields = ('father_name', 'mother_name', 'phone', 'address', 'ip_address')
    readonly_fields = ('created_at', 'ip_address', 'display_full_info')
    fieldsets = (
        ('Ota-Ona Maʼlumotlari', {
            'fields': ('father_name', 'mother_name')
        }),
        ('Bola Haqida', {
            'fields': ('child_gender', 'child_age', 'child_dob')
        }),
        ('Aloqa Maʼlumotlari', {
            'fields': ('phone', 'address')
        }),
        ('Dastur', {
            'fields': ('program',)
        }),
        ('Qoʻshimcha', {
            'fields': ('ip_address', 'created_at', 'display_full_info')
        }),
    )
    list_per_page = 20
    date_hierarchy = 'created_at'

    def display_names(self, obj):
        return f"{obj.father_name} & {obj.mother_name}"
    display_names.short_description = "Ota-Ona"

    def child_info(self, obj):
        gender = "👦" if obj.child_gender == 'male' else "👧"
        return f"{gender} {obj.child_age} yosh"
    child_info.short_description = "Bola"

    def contact_info(self, obj):
        return format_html(f"<a href='tel:{obj.phone}'>{obj.phone}</a><br>{obj.address[:30]}...")
    contact_info.short_description = "Aloqa"

    def program_link(self, obj):
        if obj.program:
            return format_html(
                f"<a href='/admin/kindergarten/program/{obj.program.id}/change/'>{obj.program}</a>"
            )
        return "-"
    program_link.short_description = "Dastur"

    def display_full_info(self, obj):
        return format_html(
            f"""
            <div style='background:#f8f8f8; padding:10px; border-radius:5px;'>
                <strong>Toʻliq maʼlumot:</strong><br>
                Ota: {obj.father_name}<br>
                Ona: {obj.mother_name}<br>
                Bola: {obj.get_child_gender_display()}, {obj.child_age} yosh<br>
                Tugʻilgan sana: {obj.child_dob}<br>
                Tel: <a href='tel:{obj.phone}'>{obj.phone}</a><br>
                Manzil: {obj.address}<br>
                IP: {obj.ip_address}<br>
                Roʻyxatdan oʻtgan sana: {obj.created_at}
            </div>
            """
        )
    display_full_info.short_description = "Toʻliq maʼlumotnoma"

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('name', 'age_range', 'enrollment_count')
    search_fields = ('name', 'description')
    
    def age_range(self, obj):
        return getattr(obj, 'age_group', 'N/A')
    age_range.short_description = "Yosh oraligʻi"

    def enrollment_count(self, obj):
        count = obj.enrollment_set.count()
        return format_html(
            f"<a href='/admin/kindergarten/enrollment/?program__id__exact={obj.id}'>{count} ta</a>"
        )
    enrollment_count.short_description = "Roʻyxatdan oʻtganlar"
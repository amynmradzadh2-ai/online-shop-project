from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from apps.accounts.forms import UserChangeForm, UserCreationForm
from apps.accounts.models import User , OtpCode
from django.contrib.auth.models import Group
from django.contrib import admin

@admin.register(OtpCode)
class OtpCodeAdmin(admin.ModelAdmin):
    list_display = ('phone_number', 'code' , 'created')

class UserAdmin(BaseUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    filter_horizontal = ('groups' , 'user_permissions')

    list_display = ('email', 'phone_number', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    fieldsets = (
        (None, {
            'fields': ('email', 'password', 'phone_number', 'full_name')
        }),
        ('Permissions', {
            'fields': ('is_staff', 'is_active', 'last_login', 'is_superuser')
        }),
    )

    add_fieldsets = (
        (None, {'fields':('email' , 'password1' ,'password2' , 'phone_number' , 'full_name')}),
    )
    search_fields = ('email' , 'full_name' , 'phone_number' )
    ordering = ('full_name',)

    def get_search_results(self, request, queryset, search_term):
        queryset, may_have_duplicates = super().get_search_results(
            request,
            queryset,
            search_term,
        )
        try:
            search_term_as_int = int(search_term)
        except ValueError:
            pass
        else:
            queryset |= queryset.model.objects.filter(id=search_term_as_int)
        return queryset, may_have_duplicates
admin.site.register(User, UserAdmin)

from django.contrib import admin
from django.urls import path
from core.views import submit_form, view_fields,activate_form_field, view_submissions, add_form_field, deactivate_form_field

urlpatterns = [
    path('admin/', admin.site.urls),
    path('form/fields', view_fields),
    path('form/submit', submit_form),
    path('form/responses', view_submissions), 
    path('form/add-field', add_form_field),
    path('form/deactivate-field', deactivate_form_field),
    path('form/activate-field', activate_form_field),
]

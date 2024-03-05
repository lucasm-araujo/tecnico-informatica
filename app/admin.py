from django.contrib import admin

# Register your models here.
from .models import *
admin.site.register(Categoria)

from .models import *
admin.site.register(Produto)

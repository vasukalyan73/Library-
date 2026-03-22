from django.contrib import admin
from.models import book,Author
# Register your models here.
class bookAdmin(admin.ModelAdmin):
    # readonly_fields=('slug',)
    prepopulated_fields = {'slug':('title',)}
admin.site.register(book, bookAdmin)
admin.site.register(Author)
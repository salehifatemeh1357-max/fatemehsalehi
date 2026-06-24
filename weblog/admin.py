from django.contrib import admin
from .models import Category, Post, Comment

# ثبت Category برای اینکه بتوانید دسته‌بندی بسازید
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

# ثبت Post برای اینکه بتوانید پست بسازید و دسته‌بندی را انتخاب کنید
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'created')
    list_filter = ('category', 'created')
    search_fields = ('title', 'text')

# ثبت Comment (اختیاری)
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'created')

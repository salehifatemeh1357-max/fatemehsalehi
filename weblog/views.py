from django.shortcuts import render, get_object_or_404, redirect
from .models import Post, Comment

def home(request):
    """نمایش صفحه اصلی با لیست پست‌ها (از جدید به قدیم)"""
    posts = Post.objects.all().order_by('-id')
    return render(request, 'weblog/home.html', {'posts': posts})

def search(request):
    """جستجوی پیشرفته در عنوان و متن پست‌ها"""
    query = request.GET.get('q')
    if query:
        # جستجو در عنوان یا متن (بدون حساسیت به حروف بزرگ و کوچک)
        posts = Post.objects.filter(title__icontains=query) | Post.objects.filter(text__icontains=query)
    else:
        posts = Post.objects.all().order_by('-id')
    
    return render(request, 'weblog/home.html', {'posts': posts})

def detail(request, id):
    """نمایش جزئیات یک پست و مدیریت ثبت نظر"""
    post = get_object_or_404(Post, id=id)
    
    # دریافت تمام نظرات مربوط به این پست
    # از related_name='comments' که در مدل تعریف کردیم استفاده می‌کنیم
    comments = post.comments.all().order_by('-created')

    if request.method == 'POST':
        # دریافت داده‌ها از فرم (نام و متن نظر)
        name = request.POST.get('name')
        text = request.POST.get('text')
        
        if name and text:
            # ایجاد یک آبجکت نظر جدید و متصل کردن آن به این پست
            Comment.objects.create(post=post, name=name, text=text)
            # بازگرداندن کاربر به همان صفحه برای جلوگیری از ارسال مجدد فرم با Refresh
            return redirect('detail', id=id)

    return render(request, 'weblog/detail.html', {
        'post': post,
        'comments': comments
    })

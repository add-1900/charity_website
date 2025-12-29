from django.shortcuts import render
from django.core.paginator import Paginator
from gallery.models import Gallery, Category
from contact.models import Donate
from core.models import Message
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    msgs = Message.objects.all()
    donates = Donate.objects.all()
    galleries = Gallery.objects.all()
    total_msg = msgs.count()
    total_doante = donates.count()
    total_gallery = galleries.count()
    return render(request, 'admin_core/dashboard.html', {
        'total_msg': total_msg,
        'total_doante': total_doante,
        'total_gallery': total_gallery,
    })

@login_required
def gallery(request):
    galleries = Gallery.objects.all().order_by('-id')
    paginator = Paginator(galleries, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    categories = Category.objects.all()
    return render(request, 'admin_core/gallery.html', {
        'galleries': galleries,
        'categories': categories,
        'page_obj': page_obj
    })

@login_required
def message(request):
    msgs = Message.objects.all().order_by('-id')
    total_msg = msgs.count()
    return render(request, 'admin_core/message.html', {
        'msgs': msgs,
        'total_msg': total_msg
    })
@login_required
def bank(request):
   donates = Donate.objects.all().order_by('-id')
   return render(request, 'admin_core/banks.html', {
       'donates': donates
   })

def login(request):
    return render(request, "admin_core/login.html")


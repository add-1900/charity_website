from django.shortcuts import render,redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from gallery.models import Category, Gallery as Gallery_view
from contact.models import Donate
from .forms import MessageForm
from django.contrib.auth.decorators import login_required
from core.models import Message
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

class Index(View):
    def get(self, *args, **kwargs):
        return render(self.request, 'index.html', context={'index':True})
    

class About(View):
    def get(self, *args, **kwargs):
        return render(self.request, 'about.html', context={})
    

class Team(View):
    def get(self, *args, **kwargs):
        return render(self.request, 'team.html', context={})
    

class Gallery(View):
    def get(self, request, *args, **kwargs):
        categories = Category.objects.all()
        galleries = Gallery_view.objects.all()
        return render(request, 'gallery.html', {
            'categories': categories,
            'galleries': galleries
        })


class Event(View):
    def get(self, *args, **kwargs):
        return render(self.request, 'event.html', context={})
    

class Blog(View):
    def get(self, *args, **kwargs):
        return render(self.request, 'blog.html', context={})
    

class BlogDetail(View):
    def get(self, *args, **kwargs):
        return render(self.request, 'blog_detail.html', context={'detail':True})


class Achievement(View):
    def get(self, *args, **kwargs):
        return render(self.request, 'achievement.html', context={})
     




class Contact(View):
    def get(self, request, *args, **kwargs):
        form = MessageForm()
        donates = Donate.objects.all()
        return render(request, 'contact.html', {
            'donates': donates,
            'form': form
        })

    def post(self, request, *args, **kwargs):
        form = MessageForm(request.POST)
        if form.is_valid():
            message_obj = form.save()

            subject = "New Contact Message"
            message = f"Message from {message_obj.name}:\n\n{message_obj.message}"
            recipient = settings.EMAIL_HOST_USER 
            sender = message_obj.email            

            # send email
            send_mail(
                subject,
                message,
                sender,               
                [recipient],           
                fail_silently=False
            )

            messages.success(request, "Message successfully sent to admin!")
            return redirect('contact')

        donates = Donate.objects.all()
        return render(request, 'contact.html', {
            'donates': donates,
            'form': form
        })


@login_required
def deleteMessage(request, pk):
    media = get_object_or_404(Message, pk=pk)
    media.delete()
    messages.success(request, "Message deleted successfully!")
    return redirect('/admin_core/message')









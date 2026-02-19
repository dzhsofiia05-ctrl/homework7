from django.shortcuts import render
from base.models import MyBaseinfo
from cms.models import MySkills

# Create your views here.

def dark(request):
    mybaseinfo = MyBaseinfo.objects.first()
    return render(request, 'dark.html', {'mybaseinfo': mybaseinfo})

def blog_post_dark(request):
    myskills = MySkills.objects.first()
    return render(request, 'blog-post-dark.html', {'myskills': myskills})


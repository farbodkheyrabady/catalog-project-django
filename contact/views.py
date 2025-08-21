from django.shortcuts import render
from .models import Contact
def about(request):
    return render(request, 'contact/about.html')
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        ms = request.POST.get('ms')
        inquiry = request.POST.get('inquiry')
        Contact.objects.create(name=name, email=email, message=ms,inquiry=inquiry)
    return render(request, 'contact/contact.html')
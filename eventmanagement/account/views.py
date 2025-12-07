
from django.shortcuts import render
from django.views import View


# from django.shortcuts import render, Htt
# Create your views here.
# def index(request):
#     return render(request, 'account/index.html')

# def login(request):
#     return render(request, 'account/login.html')
class LoginView(View):
    template_name = 'login.html'

    def get(self,request):
        return render(request, self.template_name)
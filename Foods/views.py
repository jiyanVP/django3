from django.shortcuts import render,redirect
from django.views import View
from .models import Food

class ListView(View):
    def get(self,request):
        food = Food.objects.all()
        return render(request, 'index.html',{'food':food})

class DetailView(View):
    def get(self,request,pk):
        food = Food.objects.filter(id=pk).first()
        return render(request, 'details.html',{'food':food})

class CreateVIew(View):
    def get(self,request):
        return render(request, 'create.html')

    def post(self,request):
        tittle = request.POST.get('tittle')
        created_region = request.POST.get('created_region')
        price = request.POST.get('price')
        tarkibi = request.POST.get('tarkibi')
        desc = request.POST.get('desc')

        food = Food.objects.create(
            tittle = tittle,
            created_region = created_region,
            price = price,
            tarkibi = tarkibi,
            desc = desc
        )
        food.save()
        return redirect('index')

class UpdateView(View):
    def get(self,request,pk):
        food = Food.objects.filter(id=pk).first()
        return render(request, 'create.html',{'food':food})

    def post(self,request,pk):
        food = Food.objects.filter(id=pk).first()

        food.tittle = request.POST.get('tittle')
        food.created_region = request.POST.get('created_region')
        food.price = request.POST.get('price')
        food.tarkibi = request.POST.get('tarkibi')
        food.desc = request.POST.get('desc')

        food.save()
        return redirect('index')

class DeleteVIew(View):
    def get(self,request,pk):
        food = Food.objects.filter(id=pk).first()
        food.delete()
        return redirect('index')




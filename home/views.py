from django.shortcuts import render
from home.models import Task
from django.contrib import messages



def home(request):
    if request.method == "POST":
        task = request.POST.get('task')
        descriptions = request.POST.get('descriptions')
        task= Task(task=task,descriptions=descriptions)
        task.save()
        messages.success(request,'Your task has been added sucessfully')
    return render(request,'home.html')
    
def todo(request):
    task = Task.objects.all()
    context={'items':task}
    return render(request,'task.html',context)


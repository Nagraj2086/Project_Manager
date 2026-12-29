from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import *
from django.db.models import Q
from django.contrib import messages
# Create your views here.

def register(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('dashboard')
    else:
        form=UserCreationForm()
    return render(request,'registration/register.html',{'form':form})

@login_required
def dashboard(request):
    if request.method=='POST':
        name=request.POST.get('name')
        desc=request.POST.get('description','')
        project=Project.objects.create(name=name,description=desc,owner=request.user)
        project.members.add(request.user)
        return redirect('project_board',pk=project.pk)
    projects=Project.objects.filter(Q(owner=request.user)|Q(members=request.user)).distinct()
    return render(request,'boards/dashboard.html',{'projects':projects})

@login_required
def project_board(request,pk):
    project=get_object_or_404(Project,pk=pk)
    if request.user!=project.owner and request.user not in project.members.all():
        return redirect('dashboard')
    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'add_member':
            username = request.POST.get('username', '').strip()
            try:
                user_to_add = User.objects.get(username__iexact=username)
                project.members.add(user_to_add)
                messages.success(request, f"{user_to_add.username} added to the project!")
            except User.DoesNotExist:
                messages.error(request, f"User '{username}' does not exist. Register that account first.")
            return redirect('project_board', pk=project.pk)  # match your URL param name
        elif action == 'create_task':
            title = request.POST.get('title', '').strip()
            description = request.POST.get('description', '').strip()
            assigned_to_id = request.POST.get('assigned_to')

            assigned_user = None
            if assigned_to_id:
                assigned_user = User.objects.filter(id=assigned_to_id).first()

            if title:
                Task.objects.create(
                    project=project,
                    title=title,
                    description=description,
                    assigned_to=assigned_user,
                )
                messages.success(request, "Task created successfully!")
            return redirect('project_board', pk=project.pk)

    context={
        'project':project,'todo_tasks':project.tasks.filter(status='TODO'),'doing_tasks':project.tasks.filter(status='DOING'),'done_tasks':project.tasks.filter(status='DONE')
    }
    return render(request,'boards/board.html',context)


def update_task_status(request,task_id,status):
    task=get_object_or_404(Task,id=task_id)
    if status in ['TODO','DOING','DONE']:
        task.status=status
        task.save()
    return redirect('project_board',pk=task.project.pk)


@login_required
def task_detail(request,task_id):
    task=get_object_or_404(Task,id=task_id)
    if request.method=='POST':
        text=request.POST.get('text')
        if text:
            Comment.objects.create(task=task,author=request.user,text=text)
        return redirect('task_detail',task_id=task.id)
    return render(request,'boards/task_detail.html',{'task':task})

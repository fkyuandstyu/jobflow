from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Workspace, Project, Task

# Create your views here.


@login_required  # 確保只有登入的人能看
def dashboard(request):
    # 1. 撈出這個使用者擁有的所有工作區
    workspaces = Workspace.objects.filter(owner=request.user)

    # 2. 撈出這些工作區下所有的任務 (簡單示範)
    # 我們先拿該使用者名下所有工作區內的所有任務
    tasks = Task.objects.filter(project__workspace__owner=request.user)

    context = {
        "workspaces": workspaces,
        "tasks": tasks,
    }

    # 3. 把資料傳給 HTML 範本
    return render(request, "tasks/dashboard.html", context)

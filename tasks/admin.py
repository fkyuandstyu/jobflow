from django.contrib import admin
from .models import Workspace, Project, Task


# 註冊 Workspace 模型
@admin.register(Workspace)
class WorkspaceAdmin(admin.ModelAdmin):
    # 在列表頁面顯示的欄位
    list_display = ("name", "owner", "created_at")
    # 提供搜尋功能的欄位
    search_fields = ("name", "owner__username")


# 註冊 Project 模型
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "workspace", "created_at")
    # 右側欄位過濾器（方便按 Workspace 篩選專案）
    list_filter = ("workspace",)
    search_fields = ("title",)


# 註冊 Task 模型
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "is_completed", "due_date")
    # 可以按完成狀態或所屬專案篩選
    list_filter = ("is_completed", "project")
    search_fields = ("title",)

import flet as ft

# 任务列表
def main(page: ft.Page):
    # 添加任务 点击事件触发
    def add_clicked(e):
        page.add(ft.Checkbox(label=new_task.value))
        new_task.value = ""
        page.update()

    # 新建任务输入框
    new_task = ft.TextField(hint_text="输入任务")

    # 添加任务按钮
    page.add(new_task, ft.FloatingActionButton(icon=ft.icons.ADD, on_click=add_clicked))

ft.app(target=main)
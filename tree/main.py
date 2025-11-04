import flet as ft

def main(page: ft.Page):
    page.title = "我的 Flet 应用"

    def check_item_clicked(e):
        e.control.checked = not e.control.checked
        page.update()

    page.appbar = ft.AppBar(
        title=ft.Text("AppBar Example"),
        actions=[
            ft.IconButton(ft.icons.WB_SUNNY_OUTLINED),
            ft.IconButton(ft.icons.FILTER_3),
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem(text="Item 1"),
                    ft.PopupMenuItem(),  # divider
                    ft.PopupMenuItem(
                        text="Checked item", checked=False, on_click=check_item_clicked
                    ),
                ]
            ),
        ]
    )

    # 路由改变时的处理函数
    def route_change(e):
        page.views.clear()
        
        if page.route == "/" or page.route == "":
            page.views.append(
                ft.View(
                    route="/",
                    controls=[
                        ft.AppBar(title=ft.Text("首页")),
                        ft.Text("欢迎来到首页！", size=20),
                        ft.ElevatedButton("前往设置", on_click=lambda _: page.go("/settings")),
                        ft.Container(
                            content=ft.Column([
                                ft.Text("功能列表:", weight=ft.FontWeight.BOLD),
                                ft.Text("• 功能 1"),
                                ft.Text("• 功能 2"),
                                ft.Text("• 功能 3"),
                            ]),
                            margin=20,
                            padding=10,
                            border=ft.border.all(1, ft.colors.GREY_300),
                            border_radius=10
                        )
                    ]
                )
            )
        elif page.route == "/settings":
            page.views.append(
                ft.View(
                    route="/settings",
                    controls=[
                        ft.AppBar(title=ft.Text("设置")),
                        ft.Text("这里是设置页面。", size=18),
                        ft.Switch(label="启用通知", value=True),
                        ft.Dropdown(
                            label="主题选择",
                            options=[
                                ft.dropdown.Option("浅色模式"),
                                ft.dropdown.Option("深色模式"),
                            ]
                        ),
                        ft.Row([
                            ft.ElevatedButton("保存设置"),
                            ft.ElevatedButton("返回首页", on_click=lambda _: page.go("/"))
                        ])
                    ]
                )
            )
        else:
            page.views.append(
                ft.View(
                    route=page.route,
                    controls=[
                        ft.AppBar(title=ft.Text("页面未找到")),
                        ft.Text("抱歉，您访问的页面不存在！", color=ft.colors.RED),
                        ft.ElevatedButton("返回首页", on_click=lambda _: page.go("/"))
                    ]
                )
            )
        
        page.update()

    def view_pop(e):
        if len(page.views) > 1:
            page.views.pop()
            top_view = page.views[-1]
            page.go(top_view.route)

    # 绑定事件
    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    # 初始化：跳转到首页
    page.go(page.route)

ft.app(target=main)
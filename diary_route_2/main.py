import flet as ft
from datetime import datetime

def main(page: ft.Page):
    # 页面设置
    page.title = "一周心情日志"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.window.width = 400
    page.window.height = 600
    page.window.resizable = False
    
    # 存储每天的心情数据
    mood_data = {
        "Monday": "", 
        "Tuesday": "", 
        "Wednesday": "",
        "Thursday": "", 
        "Friday": "",
        "Saturday": "", 
        "Sunday": ""
    }
    
    # 工厂函数：创建导航处理器
    def create_navigation_handler(day: str):
        # 闭包函数
        def handler(e):
            page.go(f"/mood/{day}")
        return handler
    
    # 工厂函数：创建保存处理器
    def create_save_handler(day: str, mood_input: ft.TextField):
        # 使用闭包函数
        def handler(e):
            mood_text = mood_input.value
            mood_data[day] = mood_text
            
            page.snack_bar = ft.SnackBar(
                content=ft.Text("心情记录已保存！", color=ft.colors.WHITE),
                bgcolor=ft.colors.GREEN_600,
                duration=2000
            )
            page.snack_bar.open = True
            page.update()
            page.go("/")
        return handler
    
    # 导航回主页
    def navigate_to_home(e):
        page.go("/")
    
    # 创建主页面视图
    def create_main_view():
        title = ft.Text(
            "一周心情日志", 
            size=32, 
            weight=ft.FontWeight.BOLD, 
            color=ft.colors.BLUE_800
        )
        
        subtitle = ft.Text(
            "点击对应日期记录你的心情", 
            size=16, 
            color=ft.colors.GREY_600
        )
        
        days_of_week = [
            ("周一", "Monday", ft.colors.RED_400),
            ("周二", "Tuesday", ft.colors.ORANGE_400),
            ("周三", "Wednesday", ft.colors.YELLOW_400),
            ("周四", "Thursday", ft.colors.GREEN_400),
            ("周五", "Friday", ft.colors.BLUE_400),
            ("周六", "Saturday", ft.colors.INDIGO_400),
            ("周日", "Sunday", ft.colors.PURPLE_400)
        ]
        
        day_buttons = []
        for day_name, day_key, color in days_of_week:
            has_mood = len(mood_data[day_key]) > 0
            button_text = f"{day_name} ✓" if has_mood else day_name
            
            button = ft.ElevatedButton(
                content=ft.Text(
                    button_text, 
                    size=16, 
                    weight=ft.FontWeight.W_500
                ),
                on_click=create_navigation_handler(day_key),
                style=ft.ButtonStyle(
                    color=ft.colors.WHITE,
                    bgcolor=color,
                    padding=20,
                    shape=ft.RoundedRectangleBorder(radius=10)
                ),
                width=150,
                height=60
            )
            day_buttons.append(button)

        buttons_grid = ft.Row(
            controls=day_buttons,
            wrap=True,
            spacing=15,
            run_spacing=15,
            alignment=ft.MainAxisAlignment.CENTER
        )
        
        main_view = ft.View(
            route="/",
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            title,
                            subtitle,
                            ft.Container(height=30),
                            buttons_grid
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10
                    ),
                    padding=20,
                    alignment=ft.alignment.center
                )
            ],
            vertical_alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
        
        return main_view
    
    # 创建心情记录页面视图
    def create_mood_view(day: str):
        day_mapping = {
            "Monday": "周一", 
            "Tuesday": "周二", 
            "Wednesday": "周三",
            "Thursday": "周四", 
            "Friday": "周五", 
            "Saturday": "周六", 
            "Sunday": "周日"
        }
        
        day_chinese = day_mapping[day]
        
        title = ft.Text(
            f"{day_chinese}的心情记录", 
            size=28, 
            weight=ft.FontWeight.BOLD, 
            color=ft.colors.BLUE_800
        )
        
        date_display = ft.Text(
            f"记录日期: {datetime.now().strftime('%Y年%m月%d日')}", 
            size=14, 
            color=ft.colors.GREY_600
        )
        
        mood_input = ft.TextField(
            label="写下今天的心情...",
            multiline=True,
            min_lines=5,
            max_lines=10,
            value=mood_data[day],
            border_color=ft.colors.BLUE_400,
            focused_border_color=ft.colors.BLUE_700,
            border_radius=10,
            text_size=16,
            content_padding=15,
            expand=True
        )
        
        save_button = ft.ElevatedButton(
            content=ft.Text("保存心情", size=16),
            on_click=create_save_handler(day, mood_input),
            style=ft.ButtonStyle(
                color=ft.colors.WHITE,
                bgcolor=ft.colors.GREEN_600,
                padding=15,
                shape=ft.RoundedRectangleBorder(radius=10)
            ),
            width=150
        )
        
        back_button = ft.ElevatedButton(
            content=ft.Text("返回主页", size=16),
            on_click=navigate_to_home,
            style=ft.ButtonStyle(
                color=ft.colors.WHITE,
                bgcolor=ft.colors.BLUE_600,
                padding=15,
                shape=ft.RoundedRectangleBorder(radius=10)
            ),
            width=150
        )
        
        button_row = ft.Row(
            controls=[save_button, back_button],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20
        )
        
        mood_view = ft.View(
            route=f"/mood/{day}",
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            title,
                            date_display,
                            ft.Container(height=20),
                            mood_input,
                            ft.Container(height=20),
                            button_row
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        expand=True
                    ),
                    padding=20,
                    alignment=ft.alignment.top_center
                )
            ],
            vertical_alignment=ft.MainAxisAlignment.START
        )
        
        return mood_view
    
    # 路由变化处理
    def on_route_change(e):
        page.views.clear()
        
        if page.route == "/":
            page.views.append(create_main_view())
        elif page.route.startswith("/mood/"):
            day = page.route.split("/")[2]
            page.views.append(create_mood_view(day))
        
        page.update()
    
    # 返回操作处理
    def on_view_pop(e):
        if len(page.views) > 1:
            page.views.pop()
            top_view = page.views[-1]
            page.go(top_view.route)
        else:
            page.go("/")
    
    # 设置路由事件处理器
    page.on_route_change = on_route_change
    page.on_view_pop = on_view_pop
    
    # 初始化路由
    page.go("/")

# 运行应用
if __name__ == "__main__":
    ft.app(target=main)
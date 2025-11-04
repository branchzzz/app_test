import flet as ft
from datetime import datetime

class MoodDiaryApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "一周心情日志"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.padding = 20
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        
        # 存储每天的心情数据
        self.mood_data = {
            "Monday": "",
            "Tuesday": "",
            "Wednesday": "",
            "Thursday":"",
            "Friday": "",
            "Saturday": "",
            "Sunday": ""
        }
        
        # 初始化界面
        self.show_main_page()
    
    def show_main_page(self):
        """显示主页面"""
        # 清除所有视图
        self.page.clean()
        
        # 创建标题
        title = ft.Text(
            "一周心情日志",
            size=32,
            weight=ft.FontWeight.BOLD,
            color=ft.colors.BLUE_800
        )
        
        # 创建副标题
        subtitle = ft.Text(
            "点击对应日期记录你的心情",
            size=16,
            color=ft.colors.GREY_600
        )
        
        # 创建星期按钮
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
            # 检查是否有已记录的心情
            has_mood = len(self.mood_data[day_key]) > 0
            button_text = f"{day_name} ✓" if has_mood else day_name
            
            button = ft.ElevatedButton(
                content=ft.Text(
                    button_text,
                    size=16,
                    weight=ft.FontWeight.W_500
                ),
                on_click=lambda e, day=day_key: self.show_mood_page(day),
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
        
        # 创建按钮网格布局
        buttons_grid = ft.Row(
            controls=day_buttons,
            wrap=True,
            spacing=15,
            run_spacing=15,
            alignment=ft.MainAxisAlignment.CENTER
        )
        
        # 添加所有控件到页面
        self.page.add(
            ft.Column(
                controls=[
                    title,
                    subtitle,
                    ft.Container(height=30),  # 间距
                    buttons_grid
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10
            )
        )
    
    def show_mood_page(self, day: str):
        """显示心情记录页面"""
        # 清除所有视图
        self.page.clean()
        
        # 日期映射到中文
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
        
        # 创建标题
        title = ft.Text(
            f"{day_chinese}的心情记录",
            size=28,
            weight=ft.FontWeight.BOLD,
            color=ft.colors.BLUE_800
        )
        
        # 创建日期显示
        date_display = ft.Text(
            f"记录日期: {datetime.now().strftime('%Y年%m月%d日')}",
            size=14,
            color=ft.colors.GREY_600
        )
        
        # 创建心情输入框
        mood_input = ft.TextField(
            label="写下今天的心情...",
            multiline=True,
            min_lines=5,
            max_lines=10,
            value=self.mood_data[day],  # 显示已保存的内容
            border_color=ft.colors.BLUE_400,
            focused_border_color=ft.colors.BLUE_700,
            border_radius=10,
            text_size=16,
            content_padding=15,
            expand=True
        )
        
        # 保存按钮
        save_button = ft.ElevatedButton(
            content=ft.Text("保存心情", size=16),
            on_click=lambda e: self.save_mood(day, mood_input.value),
            style=ft.ButtonStyle(
                color=ft.colors.WHITE,
                bgcolor=ft.colors.GREEN_600,
                padding=15,
                shape=ft.RoundedRectangleBorder(radius=10)
            ),
            width=150
        )
        
        # 返回按钮
        back_button = ft.ElevatedButton(
            content=ft.Text("返回主页", size=16),
            on_click=lambda e: self.show_main_page(),
            style=ft.ButtonStyle(
                color=ft.colors.WHITE,
                bgcolor=ft.colors.BLUE_600,
                padding=15,
                shape=ft.RoundedRectangleBorder(radius=10)
            ),
            width=150
        )
        
        # 按钮行
        button_row = ft.Row(
            controls=[save_button, back_button],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20
        )
        
        # 添加所有控件到页面
        self.page.add(
            ft.Column(
                controls=[
                    title,
                    date_display,
                    ft.Container(height=20),  # 间距
                    mood_input,
                    ft.Container(height=20),  # 间距
                    button_row
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
                expand=True
            )
        )
        
        # 自动聚焦到输入框
        mood_input.focus()
    
    def save_mood(self, day: str, mood_text: str):
        """保存心情并返回主页"""
        self.mood_data[day] = mood_text
        
        # 显示保存成功的提示
        snack_bar = ft.SnackBar(
            content=ft.Text("心情记录已保存！", color=ft.colors.WHITE),
            bgcolor=ft.colors.GREEN_600,
            duration=2000
        )
        self.page.snack_bar = snack_bar
        self.page.snack_bar.open = True
        self.page.update()
        
        # 返回主页
        self.show_main_page()

def main(page: ft.Page):
    # 设置页面属性
    page.title = "一周心情日志"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.window.width = 400
    page.window.height = 600
    page.window.resizable = False
    
    # 初始化应用
    app = MoodDiaryApp(page)

# 运行应用
if __name__ == "__main__":
    ft.app(target=main)
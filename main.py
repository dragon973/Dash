from kivy.app import App
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class DashApp(App):
    def build(self):
        # تصميم واجهة نظيفة وخفيفة
        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        
        title_label = Label(
            text='Dash - FOSS Guard', 
            font_size=28, 
            bold=True,
            color=(0.1, 0.6, 1, 1)
        )
        
        desc_label = Label(
            text='أداتك الحرة لمراقبة النظام والبطارية', 
            font_size=16,
            color=(0.7, 0.7, 0.7, 1)
        )
        
        btn = Button(
            text='فحص النظام الآن',
            size_hint=(1, 0.3),
            background_color=(0.1, 0.5, 0.8, 1)
        )
        
        layout.add_widget(title_label)
        layout.add_widget(desc_label)
        layout.add_widget(btn)
        
        return layout

if __name__ == '__main__':
    DashApp().run()
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from host_server import start_host_server
from client_player import connect_to_host

class MainScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'

        self.host_btn = Button(text="Start Host Mode")
        self.host_btn.bind(on_press=lambda x: start_host_server())
        self.add_widget(self.host_btn)

        self.client_btn = Button(text="Start Client Mode")
        self.client_btn.bind(on_press=lambda x: connect_to_host())
        self.add_widget(self.client_btn)

class YvuusApp(App):
    def build(self):
        return MainScreen()

if __name__ == "__main__":
    YvuusApp().run()

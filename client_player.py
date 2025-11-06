from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.video import Video
import requests
from kivy.base import runTouchApp

class ClientScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'

        # Input for host IP
        self.ip_input = TextInput(hint_text="Enter host IP (e.g., 192.168.43.1:8080)")
        self.add_widget(self.ip_input)

        # Button to fetch video list
        self.list_btn = Button(text="Get Video List")
        self.list_btn.bind(on_press=self.get_video_list)
        self.add_widget(self.list_btn)

        # Video playback widget
        self.video = Video()
        self.add_widget(self.video)

    def get_video_list(self, instance):
        ip = self.ip_input.text.strip()
        try:
            resp = requests.get(f"http://{ip}/list")
            videos = resp.json()['videos']
            print("Videos available:", videos)
            # Play first video as example
            if videos:
                self.play_video(ip, videos[0])
        except Exception as e:
            print("Error connecting to host:", e)

    def play_video(self, ip, filename):
        """Stream video from host"""
        self.video.source = f"http://{ip}/videos/{filename}"
        self.video.state = 'play'

def connect_to_host():
    runTouchApp(ClientScreen())

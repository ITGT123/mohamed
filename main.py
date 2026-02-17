from kivy.app import App
from kivy.uix.label import Label
from kivy.utils import platform

if platform == 'android':
    from android.webkit import WebView
else:
    WebView = None

class MyApp(App):
    def build(self):
        if WebView:
            webview = WebView(self)
            webview.loadUrl("https://yourproject.onrender.com")
            return webview
        return Label(text="Run this on Android device")

if __name__ == '__main__':
    MyApp().run()

import sys
import random
import datetime
import threading
import subprocess

from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QTextEdit, QLineEdit, QPushButton
)

from PyQt5.QtGui import QPainter, QColor, QPen, QLinearGradient, QBrush, QFont
from PyQt5.QtCore import Qt, QTimer

import speech_recognition as sr
import pyttsx3


# -------------------------
# TEXT TO SPEECH
# -------------------------

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


# -------------------------
# BRAVE BROWSER PATH
# -------------------------

BRAVE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"

def open_brave(url):
    subprocess.Popen([BRAVE, url])


# -------------------------
# VOICE WAVE ANIMATION
# -------------------------

class VoiceWave(QWidget):

    def __init__(self):
        super().__init__()

        self.values = [20]*40

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_wave)
        self.timer.start(100)

    def update_wave(self):

        self.values = [random.randint(10,60) for _ in range(40)]
        self.update()

    def paintEvent(self,event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w = self.width()
        h = self.height()

        step = w // len(self.values)

        for i,v in enumerate(self.values):

            gradient = QLinearGradient(0,0,0,h)
            gradient.setColorAt(0,QColor("#7a5cff"))
            gradient.setColorAt(1,QColor("#00d4ff"))

            painter.setPen(QPen(QBrush(gradient),4))

            x = i*step

            painter.drawLine(x,h//2-v,x,h//2+v)


# -------------------------
# MAIN GUI
# -------------------------

class JarvisUI(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Jarvis AI")
        self.setGeometry(300,120,900,600)

        self.setStyleSheet("""
        QWidget{
            background:#0a0f1f;
            color:white;
            font-family:Segoe UI;
        }

        QTextEdit{
            background:#050a18;
            border-radius:10px;
            padding:10px;
        }

        QLineEdit{
            background:transparent;
            border:none;
            font-size:15px;
            color:white;
        }

        QPushButton{
            background:#6f63ff;
            border-radius:20px;
            padding:10px;
        }

        QPushButton:hover{
            background:#8a80ff;
        }

        #inputbar{
            background:#0d152c;
            border-radius:25px;
        }
        """)

        self.build_ui()

        self.chat("Jarvis","System online. How can I help you?")

    # ---------------------

    def build_ui(self):

        layout = QVBoxLayout()

        title = QLabel("JARVIS AI ASSISTANT")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Segoe UI",22))

        layout.addWidget(title)

        self.wave = VoiceWave()
        self.wave.setFixedHeight(120)

        layout.addWidget(self.wave)

        self.chatbox = QTextEdit()
        self.chatbox.setReadOnly(True)

        layout.addWidget(self.chatbox)

        bar = QWidget()
        bar.setObjectName("inputbar")

        barlayout = QHBoxLayout()

        plus = QPushButton("+")
        self.input = QLineEdit()
        self.input.setPlaceholderText("Write your prompt here...")
        self.input.returnPressed.connect(self.text_command)

        mic = QPushButton("🎤")
        mic.clicked.connect(self.voice_command)

        send = QPushButton("↑")
        send.clicked.connect(self.text_command)

        barlayout.addWidget(plus)
        barlayout.addWidget(self.input)
        barlayout.addWidget(mic)
        barlayout.addWidget(send)

        bar.setLayout(barlayout)

        layout.addWidget(bar)

        self.setLayout(layout)

    # ---------------------

    def chat(self,sender,msg):

        self.chatbox.append(f"<b>{sender}:</b> {msg}")

    # ---------------------

    def text_command(self):

        command = self.input.text()

        self.input.clear()

        self.chat("You",command)

        self.process(command.lower())

    # ---------------------

    def voice_command(self):

        r = sr.Recognizer()

        with sr.Microphone() as source:

            self.chat("Jarvis","Listening...")

            audio = r.listen(source)

        try:

            command = r.recognize_google(audio)

            self.chat("You",command)

            self.process(command.lower())

        except:

            self.chat("Jarvis","Sorry I didn't understand")

    # ---------------------

    def process(self,command):

        if "open youtube" in command:

            open_brave("https://youtube.com")
            response = "Opening YouTube"

        elif "open instagram" in command:

            open_brave("https://instagram.com")
            response = "Opening Instagram"

        elif "open spotify" in command:

            open_brave("https://open.spotify.com")
            response = "Opening Spotify"

        elif "time" in command:

            t = datetime.datetime.now().strftime("%H:%M")
            response = f"The time is {t}"

        elif "exit" in command:

            response = "Goodbye"
            self.chat("Jarvis",response)
            speak(response)
            sys.exit()

        else:

            response = "Command not recognized"

        self.chat("Jarvis",response)

        threading.Thread(target=speak,args=(response,),daemon=True).start()


# -------------------------
# RUN APP
# -------------------------

def main():

    app = QApplication(sys.argv)

    window = JarvisUI()

    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
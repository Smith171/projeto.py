from pygame import init, mixer, event
import time

init()
mixer.init()

mixer.music.load("ex021.mp3")
mixer.music.set_volume(1.0)
mixer.music.play()
event.wait()
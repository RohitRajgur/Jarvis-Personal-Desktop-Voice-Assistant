import eel
import playsound
from engine.features import *
from engine.command import *

def start():
    eel.init("WWW")
    playAssistantSound()
    # Launch Edge in app mode
    eel.start(
        'index.html',          # Main file
        mode='edge',           # Use Microsoft Edge
        host='localhost',
        port=8000,             # Default port, optional
        block=True             # Wait until window closes
    )
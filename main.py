from utils.clear import clear_screen
from utils.savedModel import model, filename
from utils.benchmark import tests
import tensorload as tl
import random

# Configs
BE_RUDE = False
WELCOME = "Welcome to ComposeChat, the app where you can speak with any Opencompose Model"
EMOJI = random.choice([
    "🤖", "📲", "▶️", "🎛️",
    "🎚️", "⌨️", "📺", "📡"
])
TEST = False

def home():
    clear_screen(BE_RUDE)
    print()
    border = "=" * (len(WELCOME)+20+2)
    print(border)
    print()

    message = f"{EMOJI} {WELCOME} {EMOJI}"
    print(" "*10 + message)

    print()
    print(border)
    print()

def commands(command):
    command_list = ["/bye", "/exit", "/close", "/cls", "/clear"]
    if command == "bypass":
        return command_list
    elif command in ["/bye", "/exit", "/close"]:
        exit()
    elif command in ["/cls", "/clear"]:
        clear_screen(BE_RUDE)

home()


COMPOSE = tl.from_pretrained(model, filename=filename)

if not TEST:
    while True:
        prompt = input("> ")
        if prompt in commands("bypass"):
            commands(prompt)
        print(COMPOSE.chat(prompt.capitalize()))

else:
    for test in tests:
        print(test + " > " + COMPOSE.chat(test))

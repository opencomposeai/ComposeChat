from utils.clear import clear_screen
from utils.savedModel import model, filename
from utils.benchmark import tests
from baraloda import NewLoadingBar
import tensorload as tl
import threading
import shutil
import random

# Configs
BE_RUDE = False
WELCOME = "Welcome to ComposeChat, the app where you can speak with any Opencompose Model"
EMOJI = random.choice([
    "🤖", "📲", "▶️", "🎛️",
    "🎚️", "⌨️", "📺", "📡"
])
TEST = False


def bar_length(label, max_length):
    """Largest bar (up to max_length) that fits the current terminal width."""
    columns = shutil.get_terminal_size(fallback=(80, 24)).columns
    overhead = len(label) + 19  # spinner, brackets, percent, timer, spacing
    return max(10, min(max_length, columns - overhead))


def run_with_bar(label, fn, color="cyan", length=30):
    """Run fn() in a background thread while the baraloda bar animates.
    `length` is the maximum bar width; it shrinks to fit narrow terminals."""
    result, error = {}, {}
    done = threading.Event()

    def worker():
        try:
            result["value"] = fn()
        except BaseException as exc:
            error["exc"] = exc
        finally:
            done.set()

    threading.Thread(target=worker, daemon=True).start()
    NewLoadingBar(
        bar_length(label, length), color, lambda: not done.is_set(),
        speed=0.08, prefix=label,
    )

    if not done.is_set():  # Ctrl+C cancelled the bar
        raise KeyboardInterrupt
    if "exc" in error:
        raise error["exc"]
    return result.get("value")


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

# Bar shows while the model loads
COMPOSE = run_with_bar("Loading model", lambda: tl.from_pretrained(model, filename=filename))

if not TEST:
    while True:
        prompt = input("> ")
        if prompt in commands("bypass"):
            commands(prompt)
        print(COMPOSE.chat(prompt.capitalize()))

else:
    # No live prints (they would break the bar). Results are collected silently
    # while the bar runs, then shown together at the end.
    results = []

    def run_tests():
        for test in tests:
            results.append((test, COMPOSE.chat(test)))

    run_with_bar("Running tests", run_tests, color="green", length=60)

    for test, reply in results:
        print(test + " > " + reply)

import subprocess
from sys import platform

def clear_screen(beRude=False):
    if platform.startswith("linux") or platform == "darwin":
        subprocess.run(["clear"], check=False)
        if beRude:
            print(
                "If you use Arch your PC will blow up in 3 seconds"
                if platform.startswith("linux")
                else "Interesting choice of OS you got there..."
            )

    elif platform == "win32":
        subprocess.run(["cmd", "/c", "cls"], check=False)
        if beRude:
            print("Nice OS!")
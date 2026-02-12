import time
import os
import sys
import signal

# ASCII digit font (0-9, 3 lines high)
DIGITS = {
    '0': [" ▄▄▄ ", "█   █", "█   █", "█   █", " ▀▀▀ "],
    '1': ["  ▄  ", " ▄█  ", "   █ ", "   █ ", " ▀▀▀ "],
    '2': [" ▄▄▄ ", "    █", " ▄▄▄ ", " █   ", " ▀▀▀ "],
    '3': [" ▄▄▄ ", "    █", " ▄▄▄ ", "    █", " ▀▀▀ "],
    '4': [" █  █", " █  █", " ▄▄▄ ", "    █", "    █"],
    '5': [" ▄▄▄ ", " █   ", " ▄▄▄ ", "    █", " ▀▀▀ "],
    '6': [" ▄▄▄ ", " █   ", " ▄▄▄ ", " █  █", " ▀▀▀ "],
    '7': [" ▄▄▄ ", "    █", "   █ ", "  █  ", " ▀▀▀ "],
    '8': [" ▄▄▄ ", " █  █", " ▄▄▄ ", " █  █", " ▀▀▀ "],
    '9': [" ▄▄▄ ", " █  █", " ▄▄▄ ", "    █", " ▀▀▀ "],
    ':': ["     ", "  ▄  ", "     ", "  ▄  ", "     "],
}

# Color codes (ANSI)
COLORS = {
    'green': '\033[32m',
    'cyan': '\033[36m',
    'yellow': '\033[33m',
    'reset': '\033[0m'
}
THEME = COLORS['cyan']

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def get_time_str(fmt='24'):
    t = time.localtime()
    if fmt == '24':
        return f"{t.tm_hour:02d}:{t.tm_min:02d}:{t.tm_sec:02d}"
    else:
        h = t.tm_hour % 12 or 12
        ampm = "AM" if t.tm_hour < 12 else "PM"
        return f"{h:02d}:{t.tm_min:02d}:{t.tm_sec:02d} {ampm}"

def render(text):
    lines = [""] * 5
    for ch in text:
        if ch in DIGITS:
            for i, seg in enumerate(DIGITS[ch]):
                lines[i] += seg + " "
        else:
            for i in range(5):
                lines[i] += "     "  # space for unknown char
    return "\n".join(lines)

def main():
    def sig_handler(signum, frame):
        print(f"\n{COLORS['yellow']}Clock stopped.{COLORS['reset']}")
        sys.exit(0)
    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    clear_screen()
    try:
        while True:
            now = get_time_str('24')
            frame = render(now)
            # Single ANSI escape to overwrite previous frame (no flicker)
            print(f"\033[H\033[2J{THEME}{frame}{COLORS['reset']}", end="", flush=True)
            time.sleep(0.5)  # Update every 500ms (smooth + low CPU)
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()

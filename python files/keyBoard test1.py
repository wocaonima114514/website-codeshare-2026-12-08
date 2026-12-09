from pynput import keyboard

def on_press(key):
    try:
        print(f"Pressed: {key.char}")
    except AttributeError:
        print(f"Special key: {key}")

def on_release(key):
    print(f"Released: {key}")

    if key == keyboard.Key.esc:
        print("Exiting...")
        return False
'''
with keyboard.Listener(
    on_press=on_press,
    on_release=on_release
) as listener:
    listener.join()
'''
gridLength = 19

disp_game = ["O"]*(gridLength**2)
game = []*(gridLength**2)
for i in range(gridLength**2):
    game.append(i)



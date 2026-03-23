import pyautogui
from pynput import keyboard
import time
import sys

# Store coordinates
pts = {'1': None, '2': None}

def on_press(key):
    try:
        char = key.char
        
        # Capture Point 1
        if char == '1':
            pts['1'] = pyautogui.position()
            print(f"Captured Point 1: {pts['1']}")
            
        # Capture Point 2
        elif char == '2':
            pts['2'] = pyautogui.position()
            print(f"Captured Point 2: {pts['2']}")
            
        # Check if it's a number and we have both points
        elif char.isdigit() and char not in ['1', '2']:
            if pts['1'] and pts['2']:
                count = int(char)
                print(f"Spamming {count} times...")
                
                for _ in range(count):
                    pyautogui.click(pts['1'])
                    time.sleep(0.1)
                    pyautogui.click(pts['2'])
                    time.sleep(0.1)
                
                print("Done! Press '1' or '2' to reset points, or 'esc' to quit.")
            else:
                print("Error: Set points '1' and '2' first!")
                
    except AttributeError:
        if key == keyboard.Key.esc:
            print("Exiting...")
            return False # Stops the listener

print("--- Mac-Stable Spam Tool ---")
print("1. Hover and press '1' for Point A")
print("2. Hover and press '2' for Point B")
print("3. Press a number (3-9) to start. Press 'Esc' to exit.")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
import pyautogui
from rich.progress import track

import time



if __name__ == "__main__":
        pyautogui.FAILSAFE = True

        print("Starting in 10 seconds. Please switch to the target application.")
        time.sleep(10)
        first = "FIRST MESSAGE YOU WANT TO SEND"
        message = ["ANY MESSAGE YOU WANT TO SEND"]  # You can add more messages to this list
        repeat_count = 110
        itratate = -1
        pyautogui.write(first, interval=0.05)
        pyautogui.press("enter")

        for _ in track(range(repeat_count) , description="Sending messages..."):
            itratate = (itratate + 1) % len(message)
            pyautogui.write(message[itratate], interval=0.05)
            pyautogui.press("enter")

        print("Done sending messages.")
    



from RealtimeSTT import AudioToTextRecorder

from pynput import keyboard

import win32gui

def get_key():
    pressed_key = None

    def on_press(key):
        window = win32gui.GetForegroundWindow()
        title = win32gui.GetWindowText(window)
        if "Visual Studio Code" in title:
            nonlocal pressed_key
            pressed_key = key
            return False  # Stop listening
    

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

    return pressed_key

    



if __name__ == '__main__':
    print("Test for Real Time Speech to Text")

    recorder = AudioToTextRecorder(model='base.en', language="en", compute_type="float32")

    print("Ready to Test")


    toggle = 1

    while True:



        print("Enter a command: R for record, R again for end recording, Q for quit")

        user_input = get_key()
        
        print(user_input)


        match user_input.char:
            case 'r':
                print("key r pressed: ", toggle)
                

                if(toggle == 1):
                    print("recording...")
                    recorder.start()


                else:
                    print("ending recording")
                    recorder.stop()
                    print(recorder.text())








                toggle *= -1

            case 'q':
                print("quitting program")
                break

            case _:
                print("invalid input")





    print("program ended")
        
        
        
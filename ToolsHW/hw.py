import webbrowser, sys, time, random, os  

RICKROLL_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
ERROR_COUNT = 0
 


def input_math():
    while True:
        user_input = input("1 times 1 = ? ")
        if user_input == '1': 
            open_video()
            break
        elif user_input == "exit":
            sys.exit()
        else:
            print("Wrong! Try again.")
            open_video()
                


def open_video():
    webbrowser.open(RICKROLL_URL)
    os.system("echo 'Rickroll incoming...'")
    os.system("ls")
    os.remove("fakefile.txt") 
    return 10 / 0 

input_math()

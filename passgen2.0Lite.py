import random
import string
from colorama import Fore
myself = ("""
██████   █████  ███████ ███████ ██     ██  ██████  ██████  ██████       ██████  ███████ ███    ██ ███████ ██████   █████  ████████  ██████  ██████      ██████      ██████      ██      ██ ████████ ███████ 
██   ██ ██   ██ ██      ██      ██     ██ ██    ██ ██   ██ ██   ██     ██       ██      ████   ██ ██      ██   ██ ██   ██    ██    ██    ██ ██   ██          ██    ██  ████     ██      ██    ██    ██      
██████  ███████ ███████ ███████ ██  █  ██ ██    ██ ██████  ██   ██     ██   ███ █████   ██ ██  ██ █████   ██████  ███████    ██    ██    ██ ██████       █████     ██ ██ ██     ██      ██    ██    █████   
██      ██   ██      ██      ██ ██ ███ ██ ██    ██ ██   ██ ██   ██     ██    ██ ██      ██  ██ ██ ██      ██   ██ ██   ██    ██    ██    ██ ██   ██     ██         ████  ██     ██      ██    ██    ██      
██      ██   ██ ███████ ███████  ███ ███   ██████  ██   ██ ██████       ██████  ███████ ██   ████ ███████ ██   ██ ██   ██    ██     ██████  ██   ██     ███████ ██  ██████      ███████ ██    ██    ███████ 
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               
          By LiquiditySweep-FVG""")
print(Fore.RED + f"{myself} ")
chars=string.ascii_letters + string.punctuation + string.digits
while True:
    try:
        length = int(input("Enter the length of the password desired: "))
        key=[random.choice(chars) for i in range(length)]
        print("The password is: ",''.join(key))
        break
    except:ValueError
    print("Please enter the length as a number")


#Next password generator I make will probably have a GUI.
#I feel like this one is coded better than the last one...
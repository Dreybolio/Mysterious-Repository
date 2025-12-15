
#####
#####       Hi Alex,
#####       I don't recommend looking inside this file. You might read hints you didn't want to read.
#####       This was intended for you to run as a python file. 
#####       I promise there's nothing hidden inside here!
#####       Bye Bye!
#####
import os
RUNNING = True

while(RUNNING):
    os.system('cls')
    print("Welcome to the Hints Interface! Please only use this if you get stuck!\n")
    print('''
    1) Password One (File Undergoing Crisis) -- Small Hint
    2) Password One (File Undergoing Crisis) -- Large Hint
    3) Password Two (Another History) -- Small Hint
    4) Password Two (Another History) -- Large Hint
    5) John Error -- Small Hint
    6) John Error -- Small Hint
    7) Password Three (Hex Code) -- Small Hint
    8) Password Three (Hex Code) -- Large Hint
    9) Password Three (Hex Code) -- Solution
    0) Exit
    ''')
    entered = input("Enter Input: ")

    if (entered == "1"):
        print("Only one file is asking a question. Which one is it?")
    elif (entered == "2"):
        print("The File whatami is missing its extention. Maybe it would tell you its truth if you restored it?")
    elif (entered == "3"):
        print("You'll have to be *committed* to find this. And need to *push* for victory.")
    elif (entered == "4"):
        print("The History in question is Github's commit history.")
    elif (entered == "5"):
        print("Where would all the users be stored?")
    elif (entered == "6"):
        print("In database.json, John's entry is missing. I'm pretty sure you remember what his username and password were.")
    elif (entered == "7"):
        print("You could do this by hand, but you might have an easier time writing a C program for this.")
    elif (entered == "8"):
        print("The Hex code supplied is NOT(ThePassword), just like how 0b10101111 is NOT(0b01010000)")
    elif (entered == "9"):
        print("This is the C Code I wrote to solve this problem:")
        print('''
#include <stdio.h>
int main(int argc, char* argv[]){
    unsigned char pass[] = "\\xB2\\x9E\\x92\\x92\\x90\\x8B\\x97\\xCE\\xCD\\xCC";
    unsigned char buff[256];
    for (int i = 0; i < 256; i++){
        buff[i] = ~pass[i];
    }
    printf("%s\\n", buff);
}
        ''')
    elif (entered == "0" or entered == "exit"):
        RUNNING = False
    input("Press Enter to Continue.")
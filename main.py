import time
import winsound

message= input("Please enter a message to convert to morse code!!!")
freq = 550 # Hz
dotLength = 60 # milliseconds
dashLength = dotLength * 3
pauseWords = dotLength * 7

alphaToMorse = {'a': ".-", 'b': "-...", 'c': "-.-.", 'd': "-..", 'e': ".",
                'f': "..-.", 'g': "--.", 'h': "....", 'i': "..", 'j': ".---", 'k': "-.-",
                'l': ".-..", 'm': "--", 'n': "-.", 'o': "---", 'p': ".--.", 'q': "--.-",
                'r': ".-.", 's': "...", 't': "-", 'u': "..-", 'v': "...-", 'w': ".--",
                'x': "-..-", 'y': "-.--", 'z': "--..",
                '1': ".----", '2': "..---", '3': "...--", '4': "....-", '5': ".....",
                '6': "-....", '7': "--...", '8': "---..", '9': "----.", '0': "-----",
                ' ': "/", '.': ".-.-.-", ',': "--..--", '?': "..--..", "'": ".----.",
                '@': ".--.-.", '-': "-....-", '"': ".-..-.", ':': "---...", ';': "---...",
                '=': "-...-", '!': "-.-.--", '/': "-..-.", '(': "-.--.", ')': "-.--.-",
                'á': ".--.-", 'é': "..-.."}

def text_to_morse(message):
    message_list = list(message.lower())
    morse_sentence = ""
    undefined_sentence = ""
    for char in message_list:
        if char in alphaToMorse:
            morse_sentence+= alphaToMorse[char] + '   '
        else:
            undefined_sentence+= char
    if len(undefined_sentence) != 0:
        print("Sorry there are some characters unable to be converted")
    print(morse_sentence)
    morse_audio(morse_sentence)

def beep(dur):
    winsound.Beep(freq,dur)

def pause(dur):
    time.sleep(dur/1000)

def morse_audio(morse_sentence):
    for char in morse_sentence:
        if char==".":
            beep(dotLength)
        elif char=="-":
            beep(dashLength)
        elif char=="/":
            pause(pauseWords)
        else:
            pause(dashLength)
text_to_morse(message)
import pyttsx3

engine= pyttsx3.init()

print('Welcome to Robo speaker')
print('bolne ke liye type kro, band karne ke liye "exit" likho')


while True:
    x=input('Enter what you want me to speak: ')

    if x.lower()=='exit':
        engine.say('bye ')
        engine.runAndWait()
        break

    engine.say(x)
    engine.runAndWait()

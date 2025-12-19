import os
import time

file = None

try:
    with open("file.txt", "r") as file:
        isianfile = file.read()

    if isianfile.strip() == "":
        if os.path.exists("file.txt"):
            os.remove("file.txt")
            print("✅ File removed successfully.")
    else:
        print("Opening the file")

        for i in range(0, 101, 20):
            print(f"Loading {i}%")
            time.sleep(0.05)

        print('\n')
        print('✅ File opened successfully.')
        print('\n')
        print(file.name)
        print("---------------------------")
        print(isianfile)
        print("---------------------------")
        print('Made by © ibnubachdar\n\n')
        
        option = str(input('You want to remove this file ? [Y / N] : '))
        if option == 'Y':
            os.remove("file.txt")
            print('\n')
            print("✅ File removed successfully.\n")
        else:
            print("")

except FileNotFoundError:
    print("❌ File Not Found ❌")
    print("\n")
    print("---- You have to create the file first ---- \n")
    
    inputNama = str(input("What is your name: "))
    
    while True:
        try:
            inputUmur = int(input("How old are you: "))
            break
        except ValueError:
            print("⚠ Umur must be an integer.\n")

    with open("file.txt", "w") as file:
        file.write(f'Hi! My name is {inputNama}.\n')
        file.write(f'{inputUmur} years old.')
        file.close()
        print('\n')
        print("✅ File saved successfully.")
        print('\n')
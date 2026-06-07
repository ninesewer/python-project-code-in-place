import random

# Definition of the main menu
def menu_principal():
    print("\nWelcome to the main menu")
    print("1. Log in")
    print("2. Sing in")
    print("3. Exit")
    print("4. Play to guess the number")

# Function to log in or register (you can expand it according to your needs)
def iniciar_sesion_registrarse():
    opcion = input("\nPlease choose an option: ").strip()
    
    if opcion == "1":
        nombre_usuario = input("Write your username: ")
        _contraseña = input("Write your password: ")  # The underscore indicates that it will not be used for now.
        # Here you can add the logic to verify the user's credentials
        print(f"Welcome!, {nombre_usuario}. You have logged in correctly.")
        return True
        
    elif opcion == "2":
        nombre_nuevo_usuario = input("Please write a new username: ")
        _contraseña_nueva = input("Please write a new password: ")  # The underscore indicates that it will not be used for now.
        # Here you can add the logic for registering the user.
        print(f"Welcome!, {nombre_nuevo_usuario}. You have signed it correctly.")
        return True
        
    elif opcion == "3":
        print("Thank you for using our application. See ya soon!")
        return False  # This will exit the main loop in the application's execution.
        
    elif opcion == "4":
        jugar_adivinar_numero()
        return True
        
    else:
        print("Invalid option, please select a valid option.")
        return True

# Function to play Guess the Number
def jugar_adivinar_numero():
    numero_secreto = random.randint(1, 100)
    intentos = 0
    
    while True:
        try:
            intento = int(input("Enter a number between 1 and 100: "))
            if intento < 1 or intento > 100:
                print("Please enter a number within the range.")
                continue
            intentos += 1

            if intento == numero_secreto:
                print(f"Congratulations! You guessed the number in {intentos} attempts.")
                break
            elif intento < numero_secreto:
                print("The number is higher. Try again.")
            else:
                print("The number is lower. Try again.")
        except ValueError:
            print("Please enter a valid number.")

# Run the program
ejecutando = True
while ejecutando:
    menu_principal()
    ejecutando = iniciar_sesion_registrarse()
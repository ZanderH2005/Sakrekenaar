# 'n Import wat you toelaat om die uitset skoon te maak vir die volgende gebruik
import os

def clear_screen():
    # For Windows
    if os.name == 'nt':
        os.system('cls')
    # For macOS and Linux
    else:
        os.system('clear')

def add (x, y): # 'n Plus funksie wat waarde x + met y en die resultaat teruggee
    return x + y

def subtract (x, y): # 'n Minus funksie wat waarde x - met y en die resultaat teruggee
    return x - y

def multiply (x, y): # 'n Vermenigvuldiging funksie wat waarde x * met y en die resultaat teruggee
    return x * y

def divide (x, y): # 'n Deel funksie wat waarde x / met y en die resultaat teruggee
    if y == 0: # Indien y nul(0) is word 'n boodskap vertoon, want jy kan nie met nul(0) deel nie
        print("Error: deel met nul")
        return 0
    else:
        return x / y

def calculator():
    while True:
        clear_screen() # Maak die skerm skoon vir die volgende uitset
        print("Calculator") # Print net naam
        print("----------") #Vir dekor
        print("Druk 'q' om af te sit") # Inligtings boodskap
        print("Druk 'c' om huidige uitset te verwyder") # Inligtings boodskap

        try:
            num1 = float(input("Eerste nommer: ")) #Input boodskap vir die eerste nommer
            operator = input("Kies funksie (+, -, *, /): ") # Input boodskap om die funksie +-*/ te kies
            num2 = float(input("Tweede nommer: ")) #Input boodskap vir die tweede nommer

# As die operator/funksie +-*/ is, moet dit die funksie bo, uitvoer
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            else: # Indien 'n waarde want nie 'n funksie gegee is nie, word 'n boodskap vertoon en die keuse om weer te try
                print("Verkeerde funksie!")
                input("Druk 'Enter' om voort te gaan...")
                continue # Om voort te gaan met die verkiest funksie

            print(f"Resultaat: {result}")
            input("Druk 'Enter' om voort te gaan...") # Om resultaat te sien

        except ValueError: # Indien die verkeerde waarde ingedruk word, moet 'n waarskuwing vertoon inplaas daarvan dat die program 'crash'
            choice = input("Verkeerde toevoer. Druk 'q' om die program af te sit of enige ander sleutel om weer te try: ")
            if choice.lower() == 'q':
                break # Sit program af
        except KeyboardInterrupt:
            print("\nExiting calculator.") # Om program te stop sonder om dit af te vorseer
            break

# Laat die calculator hardloop
if __name__ == "__main__":
    calculator()  
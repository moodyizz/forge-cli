while True:
    name = input("Enter your name: ").strip()
    if name == "":
        print("You didn't enter a name. Please try again...")
        continue
    else:
        print(f"Hello, {name.title()}!")
        break



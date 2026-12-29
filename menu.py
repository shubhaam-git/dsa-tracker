import runpy

while True:
    print("\n1. Add an attempt")
    print("2. What should I revise today?")
    print("3. Exit")
    choice = input("Choose 1, 2 or 3: ").strip()

    if choice == "1":
        runpy.run_path("tracker.py")
    elif choice == "2":
        runpy.run_path("revise.py")
    elif choice == "3":
        break
    else:
        print("Please type 1, 2 or 3.")
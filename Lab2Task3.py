text = ""
undo_stack = []

while True:
    print("\n1. Write Text")
    print("2. Undo")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        undo_stack.append(text)
        new_text = input("Enter text: ")
        text = text + new_text

    elif choice == 2:
        if undo_stack:
            text = undo_stack.pop()
            print("Undo successful")
        else:
            print("Nothing to undo")

    elif choice == 3:
        print("Text:", text)

    elif choice == 4:
        break
full_name = input("Введите ФИО: ").split()
initials = [word[0].upper() + "." for word in full_name]
print("".join(initials))
from colorama import init, Fore, Back, Style

# Ініціалізація: параметр autoreset=True автоматично скидає колір
# після кожного print, щоб наступний текст не був "зафарбованим"
init(autoreset=True)

print(Fore.GREEN + "Цей текст зеленого кольору")
print(Back.RED + "Цей текст на червоному фоні")
print(Style.BRIGHT + Fore.CYAN + "Яскравий блакитний текст")

# Без autoreset=True ми мали б вручну додавати Style.RESET_ALL
print(Fore.YELLOW + "Жовтий текст" + Style.RESET_ALL + " - знову звичайний текст")

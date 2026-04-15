import datetime
from msvcrt import getwch
import msvcrt
import random
import time
import os
import colors

# # UPPGIFTER
# # 1. Gör ett program som skriver ut dagens datum och tid

# os.system('cls')
# x = datetime.datetime.now()
# print(colors.bcolors.CYAN + x.strftime("%Y-%m-%d, %H:%M:%S") + colors.bcolors.DEFAULT)

# 2. Prova olika sätt att skriva ut tid/datum
# while True:
#     os.system('cls')
#     x = datetime.datetime.now()
#     print(colors.bcolors.CYAN + x.date().isoformat() + colors.bcolors.DEFAULT)
#     time.sleep(1)

# # 3. Gör så klockan uppdateras automatiskt
# while True:
#     os.system('cls')
#     x = datetime.datetime.now()
#     print(colors.bcolors.CYAN + x.strftime("%Y-%m-%d, %H:%M:%S") + colors.bcolors.DEFAULT)
#     time.sleep(1)

# 4. Gör ett tidtagarur
# print(colors.bcolors.BLUE + "Tryck på Enter för att starta tidtagaruret..." + colors.bcolors.DEFAULT)
# while True:
#     key = getwch()
#     if key == '\r':
#         while msvcrt.kbhit():
#             msvcrt.getwch()
#         timer_start = time.time()
#         show_timer = True
#         while show_timer == True:
#             os.system('cls')
#             timer_current = time.time()
#             print(colors.bcolors.GREEN + f"Tidtagarur: {round(timer_current - timer_start, 2)} sekunder." + colors.bcolors.DEFAULT)
#             print(colors.bcolors.BLUE + "Tryck på Enter för att stoppa tidtagaruret..." + colors.bcolors.DEFAULT)
#             if msvcrt.kbhit():
#                 key = msvcrt.getwch()
#                 if key == '\r' or key == '\n':
#                     show_timer = False
#             time.sleep(0.2)
#         timer_end = time.time()
#         time_result = round(timer_end - timer_start, 2)
#         print(colors.bcolors.GREEN + f"Tidtagaruret gick i {time_result} sekunder." + colors.bcolors.DEFAULT)
#     else:
#         print(colors.bcolors.RED + "Ogiltigt format, tryck på Enter för att starta tidtagaruret!" + colors.bcolors.DEFAULT)
#         continue

# 5. Lägg till klockan i ett annat program/spel du har skapat
'''
# Guessgame.PY:
# Gissa tal spel med 7 försök.

# __author__  = "Didi Sandström"
# __version__ = "2.1.0"
# __email__   = "diditimaogui.sandstrom@elev.ga.dbgy.se"
# '''

# game = True
# game_status = True
# while game == True:
#     os.system('cls')
#     answer = random.randint(1,100)
#     tries = 0
#     start_time = time.time()
#     start_date = datetime.datetime.now()
#     print(f"{colors.bcolors.YELLOW}Hello! Welcome to my number guessing game. You will only have 7 tries to guess a number between 1-100")
#     for x in range(7):
#         try:
#             guess = int(input(f"{colors.bcolors.YELLOW}Guess a number "))
#         except:
#             print(f"{colors.bcolors.RED}Ogiltigt format, skriv in en siffra!")
#             x = x - 1
#             continue
#         tries = tries + 1
#         if guess == answer:
#             end_time = time.time()
#             elapsed = round(end_time - start_time, 2)
#             print(f"{colors.bcolors.GREEN}CONGRATS YOU WON{colors.bcolors.DEFAULT}")
#             print(f"{colors.bcolors.YELLOW}Datum: {start_date.strftime('%Y-%m-%d')}")
#             print(f"{colors.bcolors.YELLOW}Tid det tog: {elapsed} sekunder")
#             break
#         elif guess == 0:
#             print(f"{colors.bcolors.BLUE}ANSWER IS: {colors.bcolors.DEFAULT}", answer)
#         elif guess > answer:
#             print(f"{colors.bcolors.YELLOW}The number is lower")
#         elif guess < answer:
#             print(f"{colors.bcolors.YELLOW}The number is higher")
#     print(f"{colors.bcolors.YELLOW}Game over")
#     print(f"{colors.bcolors.YELLOW}:", tries,"/ 7")
#     game_status = False
#     while game_status == False:
#         continue_1 = input("Do you want to continue? y/n")
#         if continue_1 == "y":
#             print("Initiating new game")
#             game = True
#             break
#         elif continue_1 == "n":
#             print("Stopping game")
#             game = False
#             break
#         else:
#             print(f"{colors.bcolors.RED}Ogiltigt format, skriv in y eller n!{colors.bcolors.YELLOW}")
#             game_status = False
#             continue

# 6. Skriv ut datum såhär: 26 March 2026
# start_date = datetime.datetime.now()
# date = start_date.strftime('%d %B %Y')
# print(colors.bcolors.PURPLE + date + colors.bcolors.DEFAULT)

# 7. Skriv ut datum såhär: 26 Mar 2026 (förkorttat)
# start_date = datetime.datetime.now()
# date_short = start_date.strftime('%d %b %Y')
# print(colors.bcolors.PURPLE + date_short + colors.bcolors.DEFAULT)

# 8. UTMANING: Skriv ut datumet med månad som namn: 26 Mars 2026 (Svensk text eller valfri)
# start_date = datetime.datetime.now()
# manader = ["Januari", "Februari", "Mars", "April", "Maj", "Juni",
#                    "Juli", "Augusti", "September", "Oktober", "November", "December"]
# manad = manader[start_date.month - 1]
# date_svensk = start_date.strftime(f'%d {manad} %Y')
# print(colors.bcolors.PURPLE + date_svensk + colors.bcolors.DEFAULT)

# 9. ÖVERKURS: Skriv ett program som frågar användaren efter ett specifikt datum (månad, dag och år) och sedan beräknar antalet dagar mellan det datumet och dagens datum.
# while True:
#     idag = datetime.date.today()
#     print(colors.bcolors.BLUE + "Skriv in ett datum" + colors.bcolors.DEFAULT)
#     try:
#         dag = int(input(colors.bcolors.YELLOW + "Skriv in dag: " + colors.bcolors.DEFAULT))
#         manad = int(input(colors.bcolors.YELLOW + "Skriv in månad: " + colors.bcolors.DEFAULT))
#         ar = int(input(colors.bcolors.YELLOW + "Skriv in år: " + colors.bcolors.DEFAULT))
#         datum = datetime.date(ar, manad, dag)
#     except:
#         print(colors.bcolors.RED + "Ogiltigt format, skriv in en siffra!" + colors.bcolors.DEFAULT)
#         continue
#     skillnad = abs((datum - idag).days)
#     print(colors.bcolors.GREEN + f"Det är {skillnad} dagar mellan {datum} och idag {idag}" + colors.bcolors.DEFAULT)

# 10. ÖVERKURS: Gör en larmklocka eller timer där man kan ställa in tid för nedräkning. Något ska hända när tiden är ute
# print(colors.bcolors.BLUE + "Ställ in nedräkning:" + colors.bcolors.DEFAULT)
# minuter = int(input(colors.bcolors.YELLOW + "Minuter: " + colors.bcolors.DEFAULT))
# sekunder = int(input(colors.bcolors.YELLOW + "Sekunder: " + colors.bcolors.DEFAULT))
# total_sekunder = (minuter * 60) + sekunder
# while total_sekunder > 0:
#     os.system('cls')
#     min_kvar = total_sekunder // 60
#     sek_kvar = total_sekunder % 60
#     print(colors.bcolors.GREEN + f"Tid kvar: {min_kvar}:{sek_kvar:02d}" + colors.bcolors.DEFAULT)
#     time.sleep(1)
#     total_sekunder -= 1
# os.system('cls')
# klocka = r'''
#        .-.-.
#   ((  (__I__)  ))
#     .'_....._'.
#    / / .12 . \ \
#   | | '  |  ' | |
#   | | 9  /  3 | |
#    \ \ '.6.' / /
#     '.`-...-'.'
#      /'-- --'\
#     `"""""""""` 
#    TIDEN ÄR UTE!'''
# print(colors.bcolors.RED + klocka + colors.bcolors.DEFAULT)

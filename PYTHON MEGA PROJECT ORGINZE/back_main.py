import os
import menu
def back_main_menu(balik_fungsi):
     while True:
          print(""" 
            PROGRAM SELESAI
            KEMBALI KE MENU = 1
            KEMBALI KE MENU UTAMA = 2
            ULANGI = 3
                """)
          pilihan = input("masukkan pilihan kamu: ")
          if pilihan== "1":
               os.system('cls' if os.name == 'nt' else 'clear')
               return
          elif pilihan== "2":
               os.system('cls' if os.name == 'nt' else 'clear')
               menu.main_menu()
          elif pilihan== "3":
               os.system('cls' if os.name == 'nt' else 'clear')
               balik_fungsi()
               return #ulangi
          else :
               print("ikuti arahan!")   
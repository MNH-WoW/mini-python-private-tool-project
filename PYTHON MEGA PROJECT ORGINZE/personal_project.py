import back_main
def KALKULATOR():
      def KAlKULATOR_UMUM():
            print("""KALKULATOR UMUM 
                     + UNTUK TAMBAH
                     - UNTUK PENGURANGAN
                     * UNTUK PERKALIAN
                     / UNTUK PEMBAGIAN
                     jika selesai ketik 
                     "done" 
                      # ======== #
                        = arahan =
                      #klik enter setiap 
                      # selesai memberikan 
                      # opreator dan angka
                      # contoh
                      # + 5
                      # - 2
                      # ========= #""")
            hasil = 0
            while True:
                  operator = input("masukkan operator: ")
                  angka = input("masukkan angka: ")
                  if angka.lower() == "done" or operator.lower() == "done":
                        break
                  try:
                        angka = float(angka)
                        if operator == "+":
                              hasil += angka
                              print(f"hasil sementara adalah {hasil}")
                        elif operator == "-":
                              hasil -= angka
                              print(f"hasil sementara adalah {hasil}")
                        elif operator == "*":
                              hasil *= angka
                              print(f"hasil sementara adalah {hasil}")
                        elif operator == "/":
                              hasil /= angka
                              print(f"hasil sementara adalah {hasil}")
                        elif operator == "**":
                              hasil **= angka
                              print(f"hasil sementara adalah {hasil}")
                  except:
                        print("masukkan angka tolong")
            print(f'hasil akhir adalah {hasil}')
            return back_main.back_main_menu(KAlKULATOR_UMUM)
      def KALKULATOR_UMUR():
            while True:
                  tahun_lahir = int(input("masukkan tahun lahir kamu: "))
                  tahun_sekarang = int(input("masuukan tahun sekarang: "))
                  total = tahun_sekarang - tahun_lahir
                  print(f"sekarang kamu berumur {total}")
                  back_main.back_main_menu(KALKULATOR_UMUR)
      def BMI_KALKULATOR():
            while True:
                  tinggi = float(input("masukkan tinggi badan kmu: "))
                  berat = float(input("masukkan berat badan kmu: "))
                  tinggiCm = tinggi/100
                  total = round(berat/(tinggiCm**2), 2)
                  if total <18.5 :
                        print(f"{total}kekuragan berat badan")
                  elif total >=18.5 or total <24.9:
                        print(f"{total}normal")
                  elif total >25.0 or total <29.9:
                        print(f"{total}kelebihan berat badan")
                  else:
                        print(f"{total}kegemukan")
                  back_main.back_main_menu(BMI_KALKULATOR)
      while True:  
            print("pilih menu kalkulator")
            print("""menu Kalkulator:
            # Kalkulator Umum ( +, /, *, -, **) = 1
            # Kalkulator BMI = 2
            # Kalkulator Umur = 3""")
            menu = input("masukkan angka menu: ")
            if menu == "1" :
                  KAlKULATOR_UMUM()
            elif menu == "2": 
                  BMI_KALKULATOR()
            elif menu == "3":
                  KALKULATOR_UMUR()
            else:
                  print("ikuti arahan !!!")
def PENGELOLA_TEKS():
     while True:  
      print("to be continue")
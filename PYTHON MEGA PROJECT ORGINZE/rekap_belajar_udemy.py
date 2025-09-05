import back_main
def UDEMY_PROJECT():
      while True: 
            def udemy_project_greeting():
                  while True:
                        print('udemy project "greeting"')
                        name = input("masukkan nama mu? ")
                        print(f"halo "+ name +" selamat datang di python")
                        return back_main.back_main_menu(udemy_project_greeting)
            def udemy_2_project_pet_name_generator():
                  while True:
                        print('udemy 2 project"pet name generator"')
                        print("selamat datang di grup generator nama peliharaan")
                        Hewan = input("masukkan jenis hewan kamu(dalam bahsa inggris) ")
                        Warna = input("masukkan warna kesukaan kamu(dalam bahasa inggris): ")
                        print("nama grup hewan kamu adalan "+Warna+" "+Hewan+"s")
                        return back_main.back_main_menu(udemy_2_project_pet_name_generator)
            def udemy_3_project_gross_pay():
                  while True:
                        print('udemy 3 project "gross pay"')
                        print("selamat datang di penghitung gaji kotor :)")
                        gaji = float(input("masukkan gaji mu persesi(tanpa titik/koma contoh 75000): "))
                        persesi = float(input("masukkan berapa sesi kamu bekerja: "))
                        total = round(gaji*persesi)
                        print(f"gaji kotor mu selama kamu bekerja adalah {total} Ribu")
                        return back_main.back_main_menu(udemy_3_project_gross_pay)
            def udemy_3_project_celcius_to_fahrenheit_converter():
                  while True:
                        print('udemy 4 project "celcius to fahrenheit converter"')
                        c = float(input("masukkan suhu celcius: "))
                        fahrenheit = c*9/5+32
                        print(f"suhu nya dalam fahreheit adalah {fahrenheit}")
                        return back_main.back_main_menu(udemy_3_project_celcius_to_fahrenheit_converter)
            def udemy_5_project_trip_calculator():
                  while True:
                        print('udemy 5 project "trip calculator"')
                        print("selamat datang di kalkulator liburan")
                        print("jika tidak ada pengeluaran isi 0")
                        print("masukkan angka tanpa koma atau titik")
                        hari = float(input("berapa hari kamu liburan? "))
                        hotel = float(input("harga hotel kamu? "))
                        pesawat = float(input("harga pesawat kamu? "))
                        kendaraan = float(input("harag sewa kendaraan? "))
                        pengeluaranLain = float(input("pengeluaran lain? "))
                        total = round(hari*hotel+kendaraan+pengeluaranLain+(2*pesawat), 2)
                        print(f"total pengeluaran liburaan kamu adalah {total}")
                        return back_main.back_main_menu(udemy_5_project_trip_calculator)
            def udemy_6_project_score_chacker():
                  while True:
                        print('udemy 6 project "score chacker"')
                        nilai = float(input("masukkan rata-rata nilai: "))
                        if nilai >=80:
                         print("Kategori A")
                        elif nilai >=70:
                         print("Katagori B")
                        else : print("Kategori C")
                        return back_main.back_main_menu(udemy_6_project_score_chacker)
            def udemy_7_project_even_or_odd():
                  while True:
                        print('udemy 7 project "even or odd"')
                        number = int(input(" Enter a number: "))
                        if number % 2 == 0:
                              print("even")
                        else : print("odd")
                        return back_main.back_main_menu(udemy_7_project_even_or_odd)
            def udemy_8_project_burger_order():
                  while True:
                        print('udemy 8 project "burger order"')
                        print("list burger order")
                        print("""selamat datang ini list nya 
                              *Burger Mini (M) : $5 
                              Normal Burger (N): $8
                              Large Burger (L) : $10 
                              *Add Mushroom : 
                              For Mini and Normal = $1 
                              For Large = $2 
                              *Extra Cheese : $1""") 
                        burger = input("masukkan jenis burger:(M / N / L)")
                        jamur = input("masukkan ukuran mushroom:(MN / L) ")
                        extraKeju = input("mau ekstra keju?(Y / N ) ")
                        if burger:
                              if burger == "M":
                                    burger = 5
                                    print("Ukuran Mini Burger")
                              elif burger == "N":
                                    burger = 8
                                    print("Ukuran Normal Burger")
                              elif burger == "L":
                                    burger = 10
                                    print("Ukuran Large Burger")
                              else : print("Harap ikuti panduan")
                        if jamur:
                              if jamur == "MN":
                                    jamur = 1
                                    print("Ukuran Normal Mushroom")
                              elif jamur == "L":
                                    jamur = 2
                                    print("Ukuran Large Mushroom")
                              else : print("Harap ikuti panduan")
                        if extraKeju :
                              if extraKeju == "Y":
                                    extraKeju = 1
                                    print("anda menggunakan keju")
                              elif extraKeju == "N":
                                    extraKeju = 0
                                    print("anda tidak menggunakan keju")
                              else : print("Harap ikuti panduan")
                        total = int(burger + jamur + extraKeju)
                        print(f"total pesanan anda {total} Ribu")
                        return back_main.back_main_menu(udemy_8_project_burger_order)  
            print("selamat datang di project udemy :>")
            print("""menu udemy project (REKAP BELAJAR) 
                  #      "GREETING = 1"
                  #      "PET NAME GENERATOR = 2"
                  #      "GROSS PAY = 3"
                  #      "CELCIUS TO FAHRENHEIT = 4"
                  #      "TRIP CALCULATOR = 5"
                  #      "SCORE CHECKER = 6"
                  #      "EVEN OR ODD = 7"
                  #      "BUERGER ORDER = 8"
                  """)
            menu = input("masukkan angka menu: ")
            if menu == "1":
                  udemy_project_greeting()
            elif menu == "2":
                  udemy_2_project_pet_name_generator()
            elif menu == "3":
                  udemy_3_project_gross_pay()
            elif menu == "4": 
                  udemy_3_project_celcius_to_fahrenheit_converter()
            elif menu == "5":
                  udemy_5_project_trip_calculator()  
            elif menu == "6":
                  udemy_6_project_score_chacker()
            elif menu == "7":
                  udemy_7_project_even_or_odd()
            elif menu == "8":
                  udemy_8_project_burger_order()
            else:
                  print("harap ikuti arahan!!")

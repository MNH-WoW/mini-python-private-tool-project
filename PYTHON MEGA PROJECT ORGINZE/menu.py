import rekap_belajar_udemy
import personal_project
def main_menu ():
      while True:  
            print(""" PILIH APA YANG ANDA INGINKAN:
                  UDEMY PROJECT: 0
                  KALKULATOR = 1
                  PENGOLAH TEKS = 2
                  KELUAR = 3""") 
            tujuan = input("masukkan pilihan kamu: ")
            if tujuan == "0":
             rekap_belajar_udemy.UDEMY_PROJECT()
            elif tujuan == "1":
             personal_project.KALKULATOR()
            elif tujuan == "2":
             personal_project.PENGELOLA_TEKS()
            elif tujuan == "3":
             break
            else:
             print("ikuti arahan !!!")

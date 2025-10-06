from ..models import Talaba

def run():
    # Talaba.objects.create(ismi = "Ulug'bek", yoshi = 20, kursi = 3, guruhi = '23.07', universiteti = 'FarDU')
    # Talaba.objects.create(ismi = "Ravshanbek", yoshi = 17, kursi = 1, guruhi = '25.07', universiteti = 'FarDU')
    # Talaba.objects.create(ismi = "Alijon", yoshi = 20, kursi = 2, guruhi = '23.15', universiteti = "TATU")
    # print("Talabalar yaratildi!")

    # birinchi_kurs = Talaba.objects.filter(kursi=1)
    # print("1-kurs talabalar:")
    # for talaba in birinchi_kurs:
    #     print(f" {talaba.ismi}, {talaba.kursi}-kurs, {talaba.universiteti}")

    # talaba = Talaba.objects.get(ismi="Alijon")
    # talaba.ismi = "Alijon 2"
    # talaba.save()
    # print("Ismi o'zgartirildi!")

    # talabalar = Talaba.objects.filter(kursi=2)
    # talabalar.update(kursi=3)
    # print("Kursi o'zgartirildi!")
    
    # talabalar = Talaba.objects.filter(yoshi__lt=18)
    # talabalar.delete()
    # print("Talaba o'chirildi!")
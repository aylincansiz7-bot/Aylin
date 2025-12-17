from datetime import datetime
def vizesayaci():
    suan = datetime.now
    print('    VİZE GERİ SAYIM PROGRAMI    ')

    try: 
        tarih_girisi= input('sınav tarihini giriniz (gun.ay.yıl saat:dakika): ') 
        
        sınav_tarihi = datetime.strptime( tarih_girisi )
        
        fark = sınav_tarihi - suan 

        if fark.total_seconds() < 0 :
            print(' sınavınızın tarihi geçmiş! ')
        
        else:
            gunler = fark.days
            saatler= fark.seconds // 3600
            dakikalar= (fark.seconds % 3600) // 60

            print(f'Sınavınıza kalan süre: ')
            print(f'{gunler} gün, {saatler} saat, {dakikalar} dakika. ')

    except ValueError:
        print(' Hata ')


vizesayaci()
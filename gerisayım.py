gerisayım = int(input(' Geri sayım süresi seçin: '))

def geri_sayım(gerisayım):


    while gerisayım >= 0 :
        if gerisayım > 0 :
            print(gerisayım)
            gerisayım -=1
        elif gerisayım == 0:
            print('Ateşle!!')
            break
        else:
            print(' geçerli sayı giriniz ')
            break
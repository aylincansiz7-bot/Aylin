import random

def sayıtahminoyunu():
    hedefsayi = random.randint(1,100)


    print('1 ile 100 arasında bir tam sayı tuttum. Sayıyı bulmaya çalış! ')

    while True:
        try:
            tahmin= int(input(' Tahminini söyle: '))
            if tahmin < hedefsayi :
                print(' Daha büyük bir sayı söyle ')
            elif tahmin > hedefsayi :
                print(' Daha küçük bir sayı söyle ')
            else:
                print(' Tebrikler!! ')
                break
        except ValueError:
            print(' Lütfen geçerli bir sayı gir ')

        
sayıtahminoyunu()





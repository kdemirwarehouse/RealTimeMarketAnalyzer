import requests
import pandas as pd
import time

URL = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
fiyatlar = []


def get_price():
    try:
        #URL'ye istek gönderiyoruz
        response = requests.get(URL) #Tarayıcının adres çubuğuna bir URL yazıp "Enter"a basmasıyla aynı şeydir.


        #2. Gelen HTTP durum kodunu kontrol ediyoruz(200 ise her şey yolunda)
        response.raise_for_status()

        #3. Veriyi JSON formatına çevirme
        data = response.json() #metni alır dictionary ye çevirir

        #4. Sözlük içindeki 'price' anahtarına ulaşıp sayıya çeviriyoruz
        price = float(data['price']) #APIdan gelen veri String formatında olur

        return price

    except Exception as e:
        print(f"Veri çekilirken bir sorun yaşandı: {e}")
        return None

try:
    while True:
        current_price = get_price()


        if current_price is not None:
            fiyatlar.append(current_price)

            print(f"Güncel fiyat: {current_price}")

            if len(fiyatlar) > 1:
                onceki_fiyat = fiyatlar[-2]
                degisim = ((current_price - onceki_fiyat) / onceki_fiyat) * 100

                print(f"Değişim oranı: %{degisim:.4f}")

                if degisim > 0:
                    print("Fiyat yükseliyor")
                elif degisim < 0:
                    print("Fiyat düşüyor")

            time.sleep(5) #5 saniyede bir güncelle
except KeyboardInterrupt:
    print("\nProgram kullanıcı tarafından durduruldu.")

    df = pd.DataFrame(fiyatlar, columns=['Fiyat'])
    df.to_csv("fiyat_gecmisi.csv", index=False)
    print("Veriler 'fiyat_gecmisi.csv' dosyasına kaydedildi")








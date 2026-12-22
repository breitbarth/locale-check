# Locale Check’e ilk katkınız

[English guide](../CONTRIBUTING.md) · [Türkçe soru sorun](https://github.com/volkan-creator/locale-check/discussions/12)

## Örneği çalıştırın

GitHub’da projeyi kendi hesabınıza çatallayın (Fork), kopyanızı bilgisayarınıza
indirin ve proje klasörünü açın. Python 3.10 veya üzeri yeterli. Ek paket
gerekmiyor. Windows’ta gerekirse `python` yerine `py` yazın.

    python -m unittest -v
    python locale_check.py examples/review/source.json examples/review/target.json

İlk komuttaki testlerin geçmesi gerekiyor. İkinci komut ise bilerek hatalı
bir çeviriyi denetliyor. Beş uyarı görmeniz ve komutun 1 çıkış koduyla
sonlanması normal. Komutun sonuna `--under /checkout` eklediğinizde
hesap bölümündeki hata elenir ve dört uyarı kalır.

## Bir görev seçin

- [Türkçe karakterler](https://github.com/volkan-creator/locale-check/issues/1) · Terminalde ödeme sözcüğü nasıl görünüyor? Satır sonlarını güvenli biçimde gösterirken Türkçe harfleri okunaklı tutabilir misiniz?
- [Tür uyuşmazlığı](https://github.com/volkan-creator/locale-check/issues/2) · Menü alanında nesne, hesap alanında metin bekleniyor. Hata iletisi bu ayrımı gösteriyor mu?
- [Bölgeye özgü alanlar](https://github.com/volkan-creator/locale-check/issues/3) · Diğer uyarıları koruyarak yalnızca fazladan eklenen banka alanını göz ardı edebilir misiniz?
- [Uyarı özeti](https://github.com/volkan-creator/locale-check/issues/4) · Örnekteki iki tür uyuşmazlığı özette doğru sayılıyor mu?

[Açık görevleri](https://github.com/volkan-creator/locale-check/labels/good%20first%20issue)
ve yorumları kontrol edin. Başlamadan önce hangi örneği deneyeceğinizi yazın.
Kendi dalınızda önce hatayı gösteren bir test ekleyin. Değişikliğin ardından
testleri tekrar çalıştırın. Yeni seçenekleri README.md dosyasında belgeleyin.
Ana dala (main) bir çekme isteği açarken görev bağlantısını, denediğiniz
komutları ve önceki ve sonraki çıktıyı paylaşın.

Kod yazmadan da yardımcı olabilirsiniz. [Hata bildiriminde](https://github.com/volkan-creator/locale-check/issues/new?template=translation-check.yml)
kullandığınız çeviri biçimini ve beklediğiniz sonucu anlatın. Müşteri bilgileri
veya gizli dosyalar yerine örnek metinler kullanın.

# Selenium ile Web Arayüzü Test Otomasyonu

Yazılım Test ve Doğrulama Teknolojileri dersi için hazırladığımız Selenium + pytest örnek projesidir.
Testler saucedemo.com ve the-internet.herokuapp.com siteleri üzerinde çalışır.

## Kurulum

Python 3.12+ ve Google Chrome gereklidir. Tarayıcı sürücüsü Selenium tarafından otomatik indirilir.

    python3 -m venv venv
    source venv/bin/activate      (Windows: venv\Scripts\activate)
    pip install -r requirements.txt

## Çalıştırma

    pytest -v                                        tüm testler
    pytest -v --headless                             tarayıcı penceresi açılmadan
    pytest -v --browser firefox                      Firefox ile
    pytest --html=rapor.html --self-contained-html   HTML rapor oluşturur

Beklenen sonuç: 9 passed, 2 xfailed, 1 failed.
İki xfail testi ve bir failed testi bilerek hatalı yazılmıştır.
Başarısız olan testin ekran görüntüsü otomatik olarak screenshots klasörüne kaydedilir.

## Proje Yapısı

- conftest.py: tarayıcı ayarları (Chrome/Firefox, headless) ve hata anında ekran görüntüsü (Ceyda)
- tests/test_ilk_test.py: kurulum ve ilk test, xfail (Arzu)
- tests/test_login.py: locator'lar (ID, CSS, XPath) ve login testi (Pelin)
- tests/test_bekleme.py: explicit wait (Elif)
- pages/login_page.py ve tests/test_login_pom.py: Page Object Model ve parametrize (Buse)
- tests/test_raporlama.py: headless, Firefox, ekran görüntüsü ve pytest-html (Ceyda)
- screenshots: test sonuçlarının ekran görüntüleri
- sunum: sunum dosyası

---

Grup 5: Arzu Bingül, Pelin Başıbüyük, Elif Nur Gürtaş, Busenaz Erdoğan, Ceyda Kırmızıbayrak
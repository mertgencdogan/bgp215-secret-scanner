# Geliştirme Notları

Projede ilk olarak API anahtarlarını koda yazmadan tutmak için .env, python-dotenv, .gitignore ve Colab Secrets yöntemlerini denedim ve hepsini tek bir fonksiyonda topladım.

İlk taramayı çalıştırdığımda sample_files içindeki sahte Google anahtarı ve sahte GitHub tokenı yakalanmadı. Kontrol edince oluşturduğum sahte anahtarların gerçek standart uzunluktan 1-2 karakter uzun kaldığını fark ettim (Google için 39, GitHub için 40 karakter olmalıymış).

Test dosyalarındaki sahte anahtarları doğru uzunluklara çekince tarayıcı 4 dosyadaki 6 sızıntının hepsini satır numarasıyla doğru buldu.

Bir diğer sorun, ilk JSON çıktısında bulunan anahtarların direkt açık halde yazılmasıydı. Gerçek kullanımda raporun kendisi de risk oluşturacağı için maskele() fonksiyonunu ekleyip ortadaki karakterleri yıldızladım.

Son olarak kodu bilgisayarda çalıştırırken google.colab modülü olmadığı için ImportError verdi, onu da try-except içine alarak hem Colab'da hem yerelde çalışır hale getirdim.

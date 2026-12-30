# Anahtarım GitHub'a Sızarsa Ne Yaparım?

1. **Anahtarı hemen iptal et:** Sızan anahtarı AWS, Google veya OpenAI panelinden hemen sil veya devre dışı bırak. Sadece GitHub'dan silmek yetmiyor çünkü botlar public repoları anında tarıyor.
2. **Yeni anahtar oluştur:** Yeni anahtarı kodun içine yazma. Yerelde `.env` dosyasına (`.gitignore` içinde olacak şekilde) veya Google Colab Secrets kısmına ekle.
3. **Git geçmişini temizle:** Dosyayı silsen bile eski commit geçmişinde anahtar görünmeye devam eder. `git filter-repo` veya BFG Repo-Cleaner ile geçmişten tamamen kaldır.
4. **Logları ve faturayı kontrol et:** Sızıntı ile iptal arasında yetkisiz istek atılmış mı veya fatura çıkmış mı diye kullanım panelini kontrol et.
5. **Önlem al:** GitHub'da Secret Scanning ve Push Protection özelliklerini aç, commit atmadan önce bu tarayıcıyı çalıştır.
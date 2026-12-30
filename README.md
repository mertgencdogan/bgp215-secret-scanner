# Gizli Bilgi Yönetimi ve Sızıntı Tarayıcısı

## Problem
Projelerde AWS, Google/Gemini, OpenAI veya GitHub gibi servislerin API anahtarlarını direkt kodun içine yazıp GitHub'a göndermek ciddi güvenlik ve fatura riski yaratıyor. Bu projede gizli bilgileri koddan ayırma yöntemleri (.env, python-dotenv, .gitignore, Colab Secrets) uygulanmış ve klasör içindeki dosyalarda regex ile anahtar sızıntısı arayan bir Python tarayıcısı yazılmıştır.

## Veri Kaynağı ve Test Dosyaları
Gerçek anahtar veya gerçek bulut hesabı kullanılmamıştır. Tüm testler `sample_files/` klasöründeki sahte dosyalarla yapılmıştır:
- `sample_files/aws_config.py` (sahte AWS anahtarları)
- `sample_files/ai_service.py` (sahte Google ve OpenAI anahtarları)
- `sample_files/deploy_settings.yaml` (sahte GitHub token ve şifre)
- `sample_files/clean_app.py` (anahtar içermeyen temiz örnek)

Anahtar desenleri AWS, Google Cloud, OpenAI ve GitHub dokümantasyonlarındaki standart öneklerden (`AKIA`, `AIza`, `sk-`, `ghp_`) alınmıştır.

## Çalıştırma
```bash
pip install -r requirements.txt
python secret_scanner.py --klasor sample_files --cikti outputs/scan_report.json
```

## Sonuçlar
Tarama sonucunda 4 dosya incelenmiş, `clean_app.py` temiz çıkmış, diğer 3 dosyada toplam 6 bulgu yakalanmıştır:

| # | Dosya | Satır | Tür | Maskeli Eşleşme | Severity |
|---|-------|-------|-----|-----------------|----------|
| 1 | ai_service.py | 1 | Google / Gemini API Key | AIza********0abc | HIGH |
| 2 | ai_service.py | 2 | OpenAI API Key | sk-p********0XyZ | CRITICAL |
| 3 | aws_config.py | 3 | AWS Access Key ID | AKIA********MPLE | CRITICAL |
| 4 | aws_config.py | 4 | AWS Secret Access Key | AWS_********KEY" | CRITICAL |
| 5 | deploy_settings.yaml | 2 | GitHub Personal Access Token | ghp_********2345 | HIGH |
| 6 | deploy_settings.yaml | 5 | Sabit Kodlanmis Parola / Anahtar | db_p********26!" | MEDIUM |

Çıktılar `outputs/` klasöründedir (`scan_report.json`, `severity_chart.png`, `akis_semasi.png`, `eylem_plani.md`).

## Sınırlılıklar
1. Regex sadece kalıba baktığı için gerçek olmayan ama formata benzeyen metinleri de yakalayabilir (false positive).
2. Base64 ile kodlanmış veya string birleştirme ile bölünmüş anahtarlar bu desenlerle bulunamaz.
3. Şu an sadece klasördeki güncel dosyaları tarıyor, eski Git commit geçmişini taramıyor.
4. Sadece metin tabanlı dosyaları okuyor, PDF veya görsel gibi binary dosyalar kapsam dışında.

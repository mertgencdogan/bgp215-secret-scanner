import json
import os
import re
from datetime import datetime
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None


PATTERNS = [
    {
        "ad": "AWS Access Key ID",
        "regex": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
        "severity": "CRITICAL",
        "oneri": "Anahtari AWS IAM uzerinden iptal edin ve yenisini .env dosyasina ekleyin.",
    },
    {
        "ad": "Google API Key",
        "regex": re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b"),
        "severity": "HIGH",
        "oneri": "Google Cloud Console uzerinden anahtari silin veya kisitlayin.",
    },
    {
        "ad": "OpenAI API Key",
        "regex": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{20,}\b"),
        "severity": "CRITICAL",
        "oneri": "OpenAI panelinden anahtari iptal edin ve .env ile kullanin.",
    },
]

IGNORE_DIRS = {".git", "__pycache__", "venv", ".venv", "outputs"}
EXTENSIONS = {".py", ".txt", ".json", ".yaml", ".yml", ".ini", ".cfg", ".md", ".env"}


def anahtar_oku():
    if load_dotenv:
        load_dotenv()

    key = os.getenv("DEMO_API_KEY")
    if key:
        return ".env / ortam degiskeni"

    try:
        from google.colab import userdata
        if userdata.get("DEMO_API_KEY"):
            return "Colab Secrets"
    except Exception:
        pass

    return "tanimli degil"


def test_dosyalari_hazirla(klasor):
    klasor.mkdir(parents=True, exist_ok=True)

    dosyalar = {
        "aws_config.py": 'AWS_REGION = "eu-central-1"\nAWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"\n',
        "google_maps_test.txt": "GOOGLE_API_KEY=AIzaSyDummyFakeKeyForTesting12345678901\n",
        "ai_client.py": 'MODEL = "gpt-4o-mini"\nOPENAI_API_KEY = "sk-proj-FakeTestKey00000000000000000000000000000000"\n',
        "temiz_dosya.py": 'import os\nAPI_KEY = os.getenv("DEMO_API_KEY")\n',
    }

    for ad, icerik in dosyalar.items():
        yol = klasor / ad
        if not yol.exists():
            yol.write_text(icerik, encoding="utf-8")


def maskele(deger):
    if len(deger) <= 10:
        return "***"
    return f"{deger[:6]}...{deger[-4:]}"


def tara(klasor):
    sonuclar = []

    for kok, alt_klasorler, dosyalar in os.walk(klasor):
        alt_klasorler[:] = [k for k in alt_klasorler if k not in IGNORE_DIRS]

        for ad in sorted(dosyalar):
            yol = Path(kok) / ad
            if yol.suffix.lower() not in EXTENSIONS:
                continue

            try:
                satirlar = yol.read_text(encoding="utf-8", errors="ignore").splitlines()
            except OSError:
                continue

            for no, satir in enumerate(satirlar, start=1):
                for p in PATTERNS:
                    for m in p["regex"].finditer(satir):
                        sonuclar.append({
                            "dosya": str(yol).replace("\\", "/"),
                            "satir": no,
                            "tur": p["ad"],
                            "maskeli_deger": maskele(m.group(0)),
                            "severity": p["severity"],
                            "oneri": p["oneri"],
                        })

    return sonuclar


def eylem_plani_yaz(yol):
    metin = """# Anahtarim GitHub'a Sizarsa Ne Yaparim?

1. Anahtari hemen iptal et: AWS, Google veya OpenAI panelinden sizan anahtari sil/devre disi birak. Sadece GitHub'dan silmek yetmez.
2. Yeni anahtar olustur: Yeni anahtari koda yazma, .env dosyasina (ve .gitignore icine) ya da Colab Secrets kismina ekle.
3. Git gecmisini temizle: Eski commit'lerde anahtar kaldigi icin git filter-repo veya BFG ile gecmisten tamamen sil.
4. Loglari ve faturayi kontrol et: Sizinti ile iptal arasinda izinsiz kullanim veya ekstra ucret olmus mu bak.
5. Onlem al: GitHub Secret Scanning / Push Protection ac ve commit atmadan once tarayiciyi calistir.
"""
    yol.write_text(metin, encoding="utf-8")


def main():
    test_klasoru = Path("sample_files")
    cikti_klasoru = Path("outputs")
    cikti_klasoru.mkdir(parents=True, exist_ok=True)

    yontem = anahtar_oku()
    print(f"Anahtar okuma yontemi: {yontem}")

    test_dosyalari_hazirla(test_klasoru)
    bulgular = tara(test_klasoru)

    rapor = {
        "tarama_tarihi": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "taranan_klasor": str(test_klasoru),
        "toplam_bulgu": len(bulgular),
        "bulgular": bulgular,
    }

    rapor_yolu = cikti_klasoru / "scan_report.json"
    rapor_yolu.write_text(json.dumps(rapor, indent=2, ensure_ascii=False), encoding="utf-8")

    eylem_plani_yaz(cikti_klasoru / "eylem_plani.md")

    print(f"Toplam bulgu: {len(bulgular)}")
    for b in bulgular:
        print(f"[{b['severity']}] {b['dosya']}:{b['satir']} - {b['tur']} ({b['maskeli_deger']})")


if __name__ == "__main__":
    main()
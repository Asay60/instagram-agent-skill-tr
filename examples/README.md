# İlk deneme / First run

Bu örnek tamamen kurgusaldır. Instagram hesabı, API anahtarı veya gerçek müşteri bilgisi gerekmez.

This fictional example needs no Instagram account, API key, or customer data.

Depo kökünden / From the repository root:

```bash
python3 skills/ig-reel/beats.py examples/tr/teklif-reels.txt --lang tr --target 30 --wpm 150 --json
```

Windows PowerShell:

```powershell
py -3 -X utf8 skills/ig-reel/beats.py examples/tr/teklif-reels.txt --lang tr --target 30 --wpm 150 --json
```

Örnek çıktıdaki `total_words` değeri 46, `total_seconds` değeri 18.4 olmalıdır. Bu, 150 sözcük/dakika varsayımına dayalı bir tahmindir; ses kaydının gerçek süresi değildir.

Expected fields: `total_words`: 46 and `total_seconds`: 18.4. This is an estimate at 150 words per minute, not recorded audio duration.

# Katkı rehberi / Contributing

1. Sorunu yeniden oluşturacak en kısa örneği ve kullandığınız Python, işletim sistemi ve ajan sürümünü paylaşın. Müşteri bilgisi, hesap kimliği, şifre veya API anahtarı eklemeyin.
2. Ayrı bir dalda küçük bir değişiklik yapın. Türkçe davranış değişikliklerinde Türkçe bir regresyon testi ekleyin; İngilizce varsayılanı da kontrol edin.
3. Depo kökünde `python -X utf8 -m unittest discover -s tests -v` çalıştırın. Değişiklik açıklamasına neyi doğruladığınızı ve neyi doğrulamadığınızı yazın.

1. Share a minimal reproduction and your Python version, operating system, and agent version. Omit customer data, account identifiers, passwords, and API keys.
2. Keep changes focused. For changes to Turkish behavior, add a Turkish regression test and check that the English default still works.
3. Run `python -X utf8 -m unittest discover -s tests -v` from the repository root. Describe what you tested and what remains unverified.

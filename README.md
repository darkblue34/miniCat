# miniCat

Claude Code için bir skill: kısa videoyu tamamen kodla çizer, Türkçe seslendirir ve MP4 üretir. Tek `<canvas>`, her kare deterministik; video yapay zekâsı kullanılmaz.

![Yedi stil](stiller.png)

- 7 çizim stili: kesme kâğıt, tarama mürekkep, riso, eskiz defteri, matematik, piksel, izometrik
- Türkçe: `edge-tts` ile seslendirme ve kelime zamanları, piksel stilinde Türkçe harfler
- Kontrol betikleri: taşan yazı, ölü an, kesme ızgarası, sesin yükseliş eğrisi

## Kurulum

Gereken: Node 18+, ffmpeg, Python + `edge-tts`.

```
git clone https://github.com/darkblue34/miniCat ~/.claude/skills/minicat
cd ~/.claude/skills/minicat
npm install
npx playwright install chromium
pip install edge-tts
```

Sonra Claude Code içinde `/minicat`. Kullanım ve komutlar: [SKILL.md](SKILL.md).

## Kaynak ve lisans

Çizim motoru, stiller ve araçlar [cth9191/animate](https://github.com/cth9191/animate) projesinden uyarlandı (MIT). Ayrıntı: [KAYNAK.md](KAYNAK.md), [LICENSE](LICENSE).

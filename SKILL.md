---
name: minicat
description: miniCat ile tamamen kodla çizilmiş kısa video üretir (tek canvas, sentez ses, Türkçe seslendirme, MP4). Yedi hazır çizim stili (kesme kâğıt, tarama mürekkep, riso, eskiz defteri, matematik, piksel, izometrik); profiller/ içinde marka profili varsa onu uygular. Kullanıcı "miniCat ile video/reel/reklam/animasyon yap" dediğinde ya da /minicat yazdığında kullan.
argument-hint: "[profil] [konu] [stil]"
---

# miniCat

Kodla video: tek `<canvas>`, her kare deterministik çizilir ve seslendirilir, başsız tarayıcı ve ffmpeg ile MP4 olur. Aşağıda `$MC` = bu klasör (skill'in kök klasörü). Komutlarda mutlak yol kullan.

## 0. Profil

`$MC/profiller/` klasöründe marka ya da seri profili varsa (her `.md` bir profil; depoya girmez, yalnız yereldir) klasörü listele ve işe uyanı oku. Profil; güvenli alan, altyazı, onay durakları, ses, stil ve dosya yerini söyler; bu dosyadaki ve `craft.md` / `grammar/` içindeki genel kurallardan **önce gelir**. Projenin kendi `CLAUDE.md` dosyası profilden de önce gelir. Uyan profil yoksa konu, süre, ses ve stil belli değilse tek seferde sor.

Gereksinim: Node 18+, ffmpeg, `$MC/node_modules` içinde Playwright (yoksa `$MC` içinde `npm install` ve `npx playwright install chromium`), Türkçe ses için Python `edge-tts`.

## Altı kural (her videoda)

| # | kural | nasıl denetlenir |
|---|---|---|
| 1 | Final anından önce 0,5-4 sn sessizlik, ardından videonun en yüksek vuruşu. Seslendirmede vuruş, onu adlandıran cümleden *önceki* durakta patlar. | `review.mjs` STORY ARC / SOUND (`TIMELINE.acts` içinde `silence` ve `gift`) |
| 2 | Her 2-4 sn'de yeni bir şey: hareket, açılma, kesme ya da tepki. | `review.mjs` DEAD BEATS |
| 3 | Ekran yazısı en az 1,25 sn kalır, saniyede 3,5 kelimeyi geçmez. | elle (seslendirme yoğunluğunu `voice.mjs` yazar) |
| 4 | Bir renk tüm videoda tek bir anlam taşır, süs için harcanmaz. | elle, storyboard'da |
| 5 | Fikri etiketle anlatma, canlandır ("kış geldi" = kapanan dükkâna kar yağar). | elle, storyboard'da |
| 6 | Ses saattir: yeni sahne cümle bitiminden ~0,3 sn sonra başlar, büyük anlar söylenen kelimeye denk gelir. | zamanları `VL(id)` / `VW(id, kelime)` ile bağla, sabit saniye yazma |

Ayrıca: ilk kare kanca; son kare, hikâyenin değiştirdiği ilk kare; gözün tutunacağı tek sabit (bir karakter ya da sahne); en az bir çok yakın plan.

## Akış

Kaç onay durağı olacağını profil söyler. Profil yoksa 1, 2 ve 3. adımların sonunda onay al.

1. **Hikâye.** [grammar/FORMATS.md](grammar/FORMATS.md) içinden olay motoruna göre format seç, [grammar/STORY.md](grammar/STORY.md) oku. Tablo: zaman, ne oluyor, sonraki sahneye köprü, sesin rolü. Her iddia kaynaklı olmalı; kaynak yeri profildedir.
2. **Görünüm.** Stili seç, en farklı 2-4 sahneyi tam kare çiz, [grammar/FRAME.md](grammar/FRAME.md) ve stilin `STYLE.md` listesinden geçir. `node $MC/tools/still.mjs <parça> 2.25,9.75 kare.png --scale 0.5`
3. **Storyboard.** `TIMELINE.board` içine sahne başına bir `{ t, title, sound, next }`; `node $MC/tools/storyboard.mjs <parça>`.
4. **Üret.** Aşağıdaki komutlar.
5. **Teslim.** Dosya yolu, süre, kontrol sonuçları (PASS/FAIL sayılarıyla), en zayıf sahne, doğrulayamadığın şey (sesi dinleyemezsin: kullanıcıdan dinlemesini iste).

## Stiller

Galeri: `stiller.png` (yeniden üretmek için `node $MC/tools/gallery.mjs stiller.png`).

| stil | görünüm | uygun olduğu yer |
|---|---|---|
| [cut-paper](styles/cut-paper/STYLE.md) | yırtık kâğıt, gölge, yüzlü karakterler | insan hikâyesi, sorun/çözüm reklamı |
| [crosshatch](styles/crosshatch/STYLE.md) | titreyen mürekkep, tarama | çizgi animasyon |
| [sketchbook](styles/sketchbook/STYLE.md) | kurşun kalem ve tek vurgu rengi | fikir anlatımı |
| [riso](styles/riso/STYLE.md) | üç mürekkepli baskı, noktalar | sıcak, dergi havası |
| [isometric](styles/isometric/STYLE.md) | izometrik ürün çizgisi | uygulama ve ürün anlatımı |
| [pixel](styles/pixel/STYLE.md) | düşük çözünürlük, 8 bit | oyun havası, teknoloji tarihi. Altyazı çok kısa olmalı |
| [math](styles/math/STYLE.md) | siyah sahne, eksen ve grafik | rakam ve oran anlatımı |

Yeni bir görünüm için [new-style.md](new-style.md) (kullanıcının gösterdiği referanstan). Başkasının çizim stilini ölçmek serbest; kodunu, karakterini, görselini kopyalama.

**Hazır karakter uyarısı:** demolardaki turuncu yıldız ("spark", `cut-paper`, `crosshatch`, `sketchbook`) Claude'un işaretine benzer. Marka işlerinde kullanma; kendi karakterini çiz.

## Parça ve komutlar

Başlangıç: `styles/<stil>/demo/` içindeki `piece.json` ve `src/` kopyalanır (düz başlangıç için `templates/piece/`, vuruşta sert kesme için `templates/beat-cut/`). Parça klasörünün yerini profil söyler.

`piece.json` içine: `"style": "<stil>"`, profilin `"safe"` değeri. `src/head.html` içindeki `SAFE` satırını da aynı değere çek (yazı merkezi `CX` ondan hesaplanır).

```
python $MC/tools/ses_tr.py <parça>          # edge-tts Ahmet: voice/<id>.mp3 + kelime zamanları
node $MC/tools/voice.mjs <parça>            # voice.wav + voice.json
node $MC/tools/build.mjs <parça>            # index.html
node $MC/tools/tile.mjs <parça> tile.png 0 24 48   # deneme kareleri, "deterministic: true" yazmalı
node $MC/tools/export.mjs <parça> --share   # renders/final.mp4 ve share.mp4
node $MC/tools/review.mjs <parça>           # ölçümler ve kontrol sayfaları
```

### Seslendirme

`<parça>/voice/script.json`:

```json
{ "lead": 0.6, "tail": 1.8, "lines": [ { "id": "kanca", "text": "Sahnenin cümleleri.", "after": 0.5 } ] }
```

Satır = sahne (birkaç cümle olabilir). `after` sonraki satırdan önceki duraktır. Sayıları yazıyla yaz. `piece.json` içine `"voice": { "file": "voice/voice.wav", "music": -12 }`. Sahneler `VOICE` zamanlarına bağlanır; `TIMELINE.narration = VOICE.lines`, `DURATION = VOICE.duration`.

- **edge-tts:** `ses_tr.py` varsayılan olarak `tr-TR-AhmetNeural` kullanır; kendi ses ayarın ve okunuş sözlüğün için `--ayar dosya.json` ve `--okunus dosya.json`.
- **ElevenLabs ya da kendi kaydın:** dosyayı `voice/<id>.mp3` olarak koy, `ses_tr.py` çalıştırma. Kelime zamanı için `<id>.words.json` (`[{"w","t0","t1"}]`) ver ya da `pip install faster-whisper`; ikisi de yoksa zamanlar harf sayısından tahmin edilir. ElevenLabs kredi harcar: toplam karakteri üretmeden önce söyle.

### Müzik, görsel, biçim

- **Kendi müziğin:** `audio/track.wav`, `piece.json` `"music": { "file": "audio/track.wav", "start": 0 }`, sonra `node $MC/tools/beats.mjs <parça>/audio/track.wav <parça> --dur <süre>`. Büyük an şarkının en yüksek vuruşuna konur. Yalnız kullanıcının verdiği ya da lisanslı parça.
- **Gerçek ekran ve logo:** `assets/` içine koy, `drawAsset('ad.png', x, y, w, h, { fit, r })`. Web sayfası için `tools/capture.mjs <url> <çıktı.png>`. Hayalî ekranı gerçek ürün gibi gösterme.
- **Birden çok biçim:** `"formats": ["9:16","4:5"]`, `export.mjs --formats 9:16,4:5`; yerleşimde `LX` / `LY` / `UNIT`. 9:16 kareyi kırpma.

## Kod kuralları

- Rastgelelik yalnız `RNG(...)`; `Math.random` ve saat yok. `index.html` elle düzenlenmez, `src/` düzenlenip yeniden derlenir.
- Kodda URL, `data:`, dış yazı tipi yok (`build.mjs` reddeder).
- Kit adlarını yeniden tanımlama: [styles/README.md](styles/README.md) → "Names a kit must not reuse".
- Hareket, köprü ve ses ayrıntıları için [craft.md](craft.md).

Kaynak ve lisans: [KAYNAK.md](KAYNAK.md).

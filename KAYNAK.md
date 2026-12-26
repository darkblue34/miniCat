# Kaynak

`kit/`, `styles/`, `tools/`, `templates/`, `grammar/`, `craft.md`, `new-style.md`: [cth9191/animate](https://github.com/cth9191/animate) (commit `7e5eb56`, 2026-10-05), MIT lisansı. Lisans metni [LICENSE](LICENSE); kopyalarken birlikte taşınır. Bu dosyalar İngilizcedir.

## miniCat'te değişenler
- `styles/pixel/kit.js`: Ç Ğ İ Ö Ş Ü Â Î Û harfleri ve Türkçe büyük harf dönüşümü.
- `tools/voice_words.py`: dil varsayılanı `tr` (`--lang`), model `small`.
- `tools/voice.mjs`: Türkçe harfleri koruyan eşleştirme, `<id>.words.json` yan dosyası, `<id>.mp3` varsayılanı.
- `tools/ses_tr.py`: yeni (edge-tts + kelime zamanları).
- `tools/build.mjs`: `piece.json` `"safe"` ile profil güvenli alanı.
- `SKILL.md`, `README.md`: yeni.

Alınmayanlar: özgün `SKILL.md` ve `intake.md`, `examples/`, `docs/`.

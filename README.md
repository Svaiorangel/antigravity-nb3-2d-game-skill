# antigravity-nb3-2d-game

Google Antigravity IDE içinde **Nano Banana 3** (`gemini-nano-banana-3`) kullanarak sıfır harici API anahtarı ve sıfır manuel maskeleme ile **2D / 2.5D animasyonlu oyun** geliştirme Agent Skill paketi.

## İçerik

- `SKILL.md`: Ajan iş akışı, referans pano kilitleme, şeffaf RGBA sprite ve walk-cycle istem kuralları, 2.5D zemin kilidi ve durum makinesi mimarisi.
- `scripts/verify_and_trim_sprites.py`: PNG IHDR `color_type == 6` (gerçek 8-bit RGBA) denetimi, `alpha >= 16` sıkı kırpma, sprite sheet dilimleme (`--cols`), ayak pivotu (`sprite_manifest.json`) ve kayıpsız RGBA `.webp` dönüştürücü.
- `assets/BRIEF_TEMPLATE.md`: Tek komutla Antigravity veya `/swarm` inşası için hazır oyun taslak şablonu.
- `assets/gameSpec.template.json`: Fizik, derinlik ve animasyon durum makinesi JSON sözleşmesi.

## Kurulum

```bash
npx skills add <github-kullanici-adiniz>/antigravity-nb3-2d-game-skill
```

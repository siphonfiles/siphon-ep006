# Ep. 005 — vocea lui Thomas (ZONOS3-Mini, CPU în Actions)

## ep005-v1 (28 nov 2026, seed 1)
91 de replici, 7,85 min de voce. ASR: `voice-tests:reports/asr_1_large-v3.md` + `asr_2_medium.en.md`.
Diferențe ignorate (doar scriere): cifre, „dollars” → „$”, minimise/minimize, programme/program, Eye/I (omofone), clients'/client's, CoinGlass/Coinglass.

| replică | problemă | acțiune |
|---|---|---|
| a8 | „a bet” auzit „I bet” (ambele modele) | **a8_s3** (seed 3, același text; ambele modele OK) |
| b10 | „Ethena” auzit „ETH” / „Ethernet” | **b10_Etheena_s2** (scris „Etheena”; ambele modele aud „Athena”, adică pronunția reală a numelui; pe ecran apare scris ETHENA) |
| d6 | „USDe” auzit „USD” (large-v3) | **d6_v8_s2** (seed 2; ambele modele aud „USDE”) |
| b2 | „Staked” → „Stakes” doar la medium.en | lăsat |

Variantele: `voice-tests:lines/ep005-fix1` (ASR `asr_3_large-v3.md`, `asr_4_medium.en.md`). Înlocuirea se face la mix: a8 ← a8_s3, b10 ← b10_Etheena_s2, d6 ← d6_v8_s2.

## Mix v1 (28 nov 2026)
`sound/ep005/ep005_mix.py` → **8:56,4** (536,4 s). Master ffmpeg loudnorm în două treceri: **-14,1 LUFS, vârf -1,5 dBFS**, 48 kHz, AAC 256k → `renders:audio/ep005_audio.m4a`. Cronologia: `graphics/motion/ep005_full.timeline.json`.

# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| d4_s3 | BAD 0.86 | b i p three sixty → bip360 | He is a co-author of BIP360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| d4_s7 | BAD 0.84 | b i p three sixty → bip 360 | He is a co-author of BIP-360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| d4_s11 | BAD 0.86 | b i p three sixty → bip360 | He is a co-author of BIP360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| e4_s3 | CHECK 0.91 | labelled → labeled; fifty → 50 | Saturday morning, one more alert. A wallet labeled Satoshi Nakamoto by the analytics firm Arkham moves 50 Bitcoin. The price drops again. |
| e4_s7 | CHECK 0.91 | labelled → labeled; fifty → 50 | Saturday morning, one more alert. A wallet labeled Satoshi Nakamoto by the analytics firm Arkham moves 50 Bitcoin. The price drops again. |
| e4_s11 | CHECK 0.91 | labelled → labeled; fifty → 50 | Saturday morning, one more alert. A wallet labeled Satoshi Nakamoto by the analytics firm Arkham moves 50 Bitcoin. The price drops again. |
| t8_s3 | OK 1.00 |  | Is this time the same? |
| t8_s7 | OK 1.00 |  | Is this time the same? |
| t8_s11 | BAD 0.83 | ∅ → after you | Is this time the same after you |

7 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| e4_s3 | Saturday@0.0s p0.35, Arkham@5.4s p0.43, moves@5.8s p0.44 |
| e4_s7 | Arkham@5.9s p0.31 |
| e4_s11 | Saturday@0.0s p0.49, Arkham@5.7s p0.43 |
| t8_s11 | after@1.8s p0.32 |

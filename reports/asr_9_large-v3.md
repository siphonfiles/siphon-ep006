# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| d4_s3 | BAD 0.86 | b i p three sixty → bip360 | He is a co-author of BIP360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| d4_s7 | BAD 0.86 | b i p three sixty → bip360 | He is a co-author of BIP360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| d4_s11 | BAD 0.86 | b i p three sixty → bip360 | He is a co-author of BIP360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| e4_s3 | CHECK 0.91 | labelled → labeled; fifty → 50 | Saturday morning, one more alert. A wallet labeled Satoshi Nakamoto by the analytics firm Arkham moves 50 bitcoin. The price drops again. |
| e4_s7 | CHECK 0.91 | labelled → labeled; fifty → 50 | saturday morning one more alert a wallet labeled satoshi nakamoto by the analytics firm arkham moves 50 bitcoin the price drops again |
| e4_s11 | CHECK 0.91 | labelled → labeled; fifty → 50 | saturday morning one more alert a wallet labeled satoshi nakamoto by the analytics firm arkham moves 50 bitcoin the price drops again |
| t8_s3 | OK 1.00 |  | Is this time the same? |
| t8_s7 | OK 1.00 |  | Is this time the same? |
| t8_s11 | BAD 0.83 | ∅ → after you | is this time the same after you |

7 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| e4_s3 | bitcoin.@6.3s p0.45 |
| t8_s11 | is@0.0s p0.40, after@1.6s p0.36 |

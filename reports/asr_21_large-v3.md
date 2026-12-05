# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a20_s3 | OK 1.00 |  | Every crash before this one hit something around Bitcoin, an exchange, a government, a fraud. This time, the fear was about the maths that guards every coin. |
| a20_s5 | OK 1.00 |  | Every crash before this one hit something around Bitcoin, an exchange, a government, a fraud. This time, the fear was about the maths that guards every coin. |
| a20_s7 | OK 1.00 |  | Every crash before this one hit something around Bitcoin, an exchange, a government, a fraud. This time, the fear was about the maths that guards every coin. |
| a20_s11 | OK 1.00 |  | Every crash before this one hit something around Bitcoin. An exchange, a government, a fraud. This time, the fear was about the maths that guards every coin. |
| c1_s3 | BAD 0.84 | the second → two; cisa → ciasr | December 2. The NSA, CIASR, and the White House's Cyber Office publish a joint statement. |
| c1_s5 | CHECK 0.90 | the second → two | December 2, the NSA, CISA, and the White House's Cyber Office publish a joint statement. |
| c1_s7 | BAD 0.84 | the second → two; cisa → cis | December 2, the NSA, CIS and the White House's Cyber Office publish a joint statement. |
| c1_s11 | CHECK 0.90 | the second → two | December 2, the NSA, CISA and the White House's Cyber Office publish a joint statement. |

4 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| c1_s11 | publish@4.9s p0.48 |

# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a20 | OK 1.00 |  | Every crash before this one hit something around Bitcoin. An exchange. A government. A fraud. This time, the fear was about the maths that guards every coin. |
| b1 | OK 1.00 |  | To spend a Bitcoin, you sign with a private key. Anyone can check that signature against your public key. |
| b2 | OK 1.00 |  | Going from the private key to the public key is easy. Going back is believed to be impossible. Bitcoin's security rests on that one-way door. |
| b3 | OK 1.00 |  | For years the threat to that door had one name, quantum computers, machines that don't yet exist at the size needed. |
| b4 | BAD 0.82 | twenty twenty six → 2026 | In the autumn of 2026, a second name appeared, AI. |
| b5 | CHECK 0.93 | nineteen seventies → 1970s | In November, Anthropic and OpenAI each published a claimed proof of a problem mathematicians had worked on since the 1970s. |
| b6 | CHECK 0.94 | twenty fifth → 25th | On November the 25th, the computer scientist Scott Aaronson wrote that he was virtually certain the AI labs were sitting on bombshells. In Cryptography |
| b7 | CHECK 0.96 | chamath → chamas | Two days later, the investor Chamas Palihapitiya, who once predicted a million-dollar Bitcoin, asked in an essay whether it would inevitably go to zero. |
| b8 | BAD 0.90 | white paper → whitepaper | Adam Back, whose work is cited in the Bitcoin whitepaper, answered in six words. |
| b9 | CHECK 0.92 | the thirtieth → 30 | On November 30, Anthropic published four papers, a theoretical attack on the maths behind the new post-quantum standards. |
| b10 | OK 1.00 |  | In its own words, the results do not have practical, real-world consequences for today's security systems. |
| b11 | OK 1.00 |  | Almost nobody quoted that sentence. |
| c1 | BAD 0.84 | the second → two; cisa → csir | December 2, the NSA, CSIR and the White House's cyber office publish a joint statement. |
| c2 | OK 1.00 |  | American AI companies, it says, have disclosed discoveries that impact the security of some cryptography currently in use. |
| c3 | OK 1.00 |  | It names no algorithm, and it adds that these advances do not present an immediate and widespread threat. |
| c4 | OK 1.00 |  | The NSA tells the owners of national security systems to move to post-quantum cryptography. Immediately. |
| c5 | OK 1.00 |  | Eight of the biggest technology companies back the guidance in a joint statement. |
| c6 | OK 1.00 |  | That evening, California time, Cloudflare's chief executive, Matthew Prince, starts answering questions on X. |
| c7 | OK 1.00 |  | Asked whether AI had cracked RSA, the encryption behind the padlock in your browser, he replies there are things worse than that. He later deleted it. |
| c8 | OK 1.00 |  | Then he writes, do not ignore this, yes we were briefed on something, yes, it's a big deal. |
| c9 | OK 1.00 |  | Asked which systems were affected he wrote, assume anything that uses RSA or elliptic curve cryptography. |
| c10 | OK 1.00 |  | Bitcoin's signatures use elliptic curves. |
| d1 | BAD 0.58 | the third → three; fourteen percent → 14; fifty thousand eight hundred dollars → 50 800 | Thursday, December 3, Bitcoin falls as much as 14% to about $50,800. |
| d2 | CHECK 0.94 | bit paine → bitpain | Bitpain, a well-known Bitcoin advocate, writes that he has sold roughly half of his Bitcoin. He says he feels morally obligated to tell his followers. |
| d3 | OK 1.00 |  | Minutes later, Hunter Beast replies. |
| d4 | BAD 0.86 | bip three sixty → b i 360 | He is a co-author of B.I.360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| d5 | OK 1.00 |  | I'll be honest," he writes, I just sold also, I live on Bitcoin, and I can't risk the volatility. |
| d6 | OK 1.00 |  | Two days later he added that he had no secret information. Markets are irrational, he wrote, and his bills are priced in dollars. |
| d7 | CHECK 0.95 | seventeen → 17 | On the blockchain, something else starts to move. Coins mined in Bitcoin's earliest days. Untouched for about 17 years. |
| d8 | CHECK 0.93 | thousand → 000; beast's → beasts | Their owners shift them to addresses that keep the public key hidden. Nearly 3,000 coins in a day by hunter-beasts count. Why now? he asks. |

12 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| b2 | Going@0.0s p0.26 |
| b4 | AI.@4.1s p0.24 |
| b6 | the@1.0s p0.28 |
| b7 | Chamas@2.4s p0.49 |
| c3 | It@0.0s p0.31 |
| c5 | Eight@0.0s p0.49 |
| c7 | there@5.6s p0.31 |
| c8 | do@1.3s p0.06 |
| c9 | he@2.0s p0.34, assume@2.9s p0.06 |
| d4 | B@1.5s p0.32 |
| d5 | I@1.9s p0.00 |
| d6 | Markets@4.3s p0.30 |
| d8 | hunter@5.8s p0.29 |

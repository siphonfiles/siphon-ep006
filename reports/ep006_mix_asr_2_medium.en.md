# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | BAD 0.80 | thirteen → 13; the fifth twenty thirteen → five 2013 | 13 years ago today, on December 5, 2013, China's central bank told its banks to stay away from Bitcoin. |
| a2 | BAD 0.80 | a thousand dollars → one 000 | Bitcoin had just passed $1,000. Within weeks, it lost about half. |
| a3 | CHECK 0.94 | mt → mount | Two months later, Mount Gox, the biggest exchange of its time, stopped withdrawals. Then it collapsed. |
| a4 | BAD 0.56 | twenty fifteen → 2015; two hundred dollars → 200; eighty five percent → 85 | By January 2015, Bitcoin was under $200, down about 85%. |
| a5 | OK 1.00 |  | It came back. Two years later, it set a new high. |
| a6 | BAD 0.82 | twenty seventeen → 2017; forty percent → 40 | September 2017. China bans token sales and orders its exchanges to close. Bitcoin drops about 40%. |
| a7 | BAD 0.71 | twenty thousand dollars → 20 000 | Three months later, it reached nearly $20,000. |
| a8 | BAD 0.73 | eighty four → 84 | Then it fell 84 percent. |
| a9 | BAD 0.89 | twenty twenty → 2020 | March 2020, a pandemic. Bitcoin loses about half its value in a day. |
| a10 | BAD 0.78 | twenty thousand dollars → 20 000 | By the end of that year, it was above $20,000. |
| a11 | BAD 0.75 | twenty twenty one → 2021 | May 2021. China bans mining. Bitcoin halves. |
| a12 | BAD 0.57 | twenty twenty two → 2022; fifteen thousand → 15 000; seventy seven percent → 77 | November 2022. FTX collapses. Bitcoin falls to about 15,000, down 77%. |
| a13 | BAD 0.88 | sixteen → 16 | 16 months later, it set a new record. |
| a14 | BAD 0.74 | the first → one; four hundred and eighty six → 486 | One website keeps count. As of December 1, Bitcoin had been declared dead 486 times. |
| a15 | OK 1.00 |  | The most frequent name on that list is Peter Schiff, the gold investor. |
| a16 | OK 1.00 |  | This week he wrote that bitcoin holders expect it to come back, as it always has, and that this time, they should sell. |
| a17 | OK 1.00 |  | So what is different this time, not the size of the fall. |
| a18 | BAD 0.63 | twenty twenty five → 2025; a hundred and twenty six thousand dollars → 126 000; twenty eighteen → 2018; twenty twenty two → 2022 | From its peak in October 2025, near $126,000, Bitcoin is down about two-thirds. In 2018 and 2022, it fell further. |
| a19 | OK 1.00 |  | What is different is the target. |
| a20 | CHECK 0.96 | maths → mass | Every crash before this one hit something around Bitcoin. An exchange. A government. A fraud. This time, the fear was about the mass that guards every coin. |
| b1 | OK 1.00 |  | To spend a Bitcoin, you sign with a private key. Anyone can check that signature against your public key. |
| b2 | OK 1.00 |  | Going from the private key to the public key is easy. Going back is believed to be impossible. Bitcoin's security rests on that one-way door. |
| b3 | OK 1.00 |  | For years the threat to that door had one name, quantum computers, machines that don't yet exist at the size needed. |
| b4 | BAD 0.76 | twenty twenty six → 2026; ai → ∅ | In the autumn of 2026, a second name appeared. |
| b5 | CHECK 0.93 | nineteen seventies → 1970s | In November, Anthropic and OpenAI each published a claimed proof of a problem mathematicians had worked on since the 1970s. |
| b6 | CHECK 0.94 | twenty fifth → 25th | On November the 25th, the computer scientist Scott Aaronson wrote that he was virtually certain the AI labs were sitting on bombshells in cryptography. |
| b7 | OK 1.00 |  | Two days later, the investor Chamath Palihapitiya, who once predicted a million-dollar Bitcoin, asked in an essay whether it would inevitably go to zero. |
| b8 | BAD 0.90 | white paper → whitepaper | Adam Back, whose work is cited in the Bitcoin whitepaper, answered in six words. |
| b9 | CHECK 0.92 | the thirtieth → 30 | On November 30, Anthropic published four papers, a theoretical attack on the maths behind the new post-quantum standards. |
| b10 | OK 1.00 |  | In its own words, the results do not have practical, real-world consequences for today's security systems. |
| b11 | OK 1.00 |  | Almost nobody quoted that sentence. |
| c1 | BAD 0.84 | the second → two; cisa → csir | December 2, the NSA, CSIR and the White House's cyber office publish a joint statement. |
| c2 | OK 1.00 |  | American AI companies, it says, have disclosed discoveries that impact the security of some cryptography currently in use. |
| c3 | OK 1.00 |  | It names no algorithm, and it adds that these advances do not present an immediate and widespread threat. |
| c4 | OK 1.00 |  | The NSA tells the owners of national security systems to move to post-quantum cryptography. Immediately. |
| c5 | OK 1.00 |  | Eight of the biggest technology companies back the guidance in a joint statement. |
| c6 | OK 1.00 |  | That evening, California time. Cloudflare's chief executive, Matthew Prince, starts answering questions on X. |
| c7 | OK 1.00 |  | Asked whether AI had cracked RSA, the encryption behind the padlock in your browser, he replies there are things worse than that. He later deleted it. |
| c8 | OK 1.00 |  | Then he writes, do not ignore this. Yes, we were briefed on something. Yes, it's a big deal. |
| c9 | OK 1.00 |  | Asked which systems were affected, he wrote, Assume anything that uses RSA or elliptic curve cryptography. |
| c10 | OK 1.00 |  | Bitcoin signs every transaction with elliptic curves. |
| d1 | BAD 0.58 | the third → three; fourteen percent → 14; fifty thousand eight hundred dollars → 50 800 | Thursday, December 3, Bitcoin falls as much as 14% to about $50,800. |
| d2 | CHECK 0.94 | bit paine → bitpain | Bitpain, a well-known Bitcoin advocate, writes that he has sold roughly half of his Bitcoin. He says he feels morally obligated to tell his followers. |
| d3 | BAD 0.67 | hunter beast → punterbeast | Minutes later, Punterbeast replies. |
| d4 | BAD 0.90 | bip three sixty → bip360 | He is a co-author of BIP360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| d5 | OK 1.00 |  | I'll be honest," he writes. I just sold also. I live on Bitcoin, and I can't risk the volatility. |
| d6 | OK 1.00 |  | Two days later he added that he had no secret information. Markets are irrational, he wrote, and his bills are priced in dollars. |
| d7 | CHECK 0.95 | seventeen → 17 | On the blockchain, something else starts to move. Coins mined in Bitcoin's earliest days. Untouched for about 17 years. |
| d8 | CHECK 0.96 | thousand → 000 | Their owners shift them to addresses that keep the public key hidden. Nearly 3,000 coins in a day by Hunter Beast's count. Why now? he asks. |
| d9 | OK 1.00 |  | Elon Musk posts that your Bitcoin is safe. For now, with a laughing emoji. |
| d10 | OK 1.00 |  | Michael Saylor writes that no practical AI or quantum attack on Bitcoin's cryptography has been publicly demonstrated. |
| d11 | OK 1.00 |  | Peter Schiff asks how that digital gold is working out. |
| d12 | BAD 0.86 | openai → open ai; two thousand and forty eight → 2048 | That day, the Financial Times reports that the discoveries came from Open AI and Anthropic, and that, according to two people familiar with them, they did not break RSA 2048. |
| d13 | OK 1.00 |  | That evening, nine bitcoin developers publish a joint statement, post-quantum signatures are now their top priority. |
| e1 | BAD 0.62 | fifty thousand dollars → 50 000 | Friday. Bitcoin Breaks Below $50,000. |
| e2 | BAD 0.70 | thirteen percent → 13; thirty five → 35; forty two thousand → 42 000 | In the evening, New York time it falls about 13% in roughly 35 minutes, under 42,000. |
| e3 | CHECK 0.96 | dollars → ∅ | Close to $4 billion of leveraged bets are liquidated in a day. |
| e4 | CHECK 0.91 | labelled → labeled; fifty → 50 | Saturday morning, one more alert. A wallet labeled Satoshi Nakamoto by the analytics firm Arkham moves 50 Bitcoin. The price drops again. |
| e4b | BAD 0.69 | forty one thousand dollars → 41 000; twenty twenty four → 2024 | By Saturday afternoon, Bitcoin is below $41,000, its lowest price since January 2024. |
| e5 | OK 1.00 |  | It wasn't Satoshi, a developer traced the coins to an early miner, and Cointelegraph reported that Arkham said its system had been hacked to add fake Satoshi labels. |
| e6 | CHECK 0.91 | eighty percent → 80 | The same day, the analyst Willy Woo told his subscribers he had sold 80% of his bitcoin. |
| f1 | OK 1.00 |  | So what is bitcoin actually doing about it? |
| f2 | CHECK 0.90 | bip three sixty hunter beast's → bip360 hunterbeast's | BIP360, HunterBeast's proposal, adds a new kind of output that does not reveal a public key until it is spent. It was added to Bitcoin's proposal repository in February. It is still a draft. |
| f3 | CHECK 0.95 | twenty twenty seven → 2027 | The nine developers, among them some of Bitcoin's best-known contributors, promised drafts by the end of January 2027. A post-quantum signature, a way to use it in Bitcoin's scripts, and at least one new type of output. |
| f4 | OK 1.00 |  | They are looking at hash-based signatures, the same family of maths that already secures Bitcoin mining. |
| f5 | CHECK 0.91 | sixty four → 64 | The catch is size. Today's signature is 64 bytes. The standard hash-based ones run to thousands. |
| f6 | OK 1.00 |  | and no upgrade can move a coin by itself, its owner has to move it. |
| f7 | CHECK 0.94 | and a half → five | By different estimates, 6.5 to 7 million Bitcoin already have their public key on the blockchain. About a third of all coins. Around a million of them are attributed to Satoshi. |
| f8 | OK 1.00 |  | Nobody knows how many of their owners will ever move them. |
| f9 | OK 1.00 |  | Adoption, the developers wrote, will depend on Bitcoin's users, like any other proposal. |
| g1 | OK 1.00 |  | So, is this time the same? |
| g2 | OK 1.00 |  | Here is what's on the record, as of the date this video was made. |
| g3 | OK 1.00 |  | No one has publicly shown a way to recover a Bitcoin private key. Not with AI. Not with a quantum computer. |
| g4 | OK 1.00 |  | The US government says the discoveries are not an immediate and widespread threat. It has not said what they are. |
| g5 | OK 1.00 |  | The fix exists on paper. It does not exist on the network yet. |
| g6 | OK 1.00 |  | Every crash before this one was about trust in people, exchanges, governments, founders. Bitcoin outlived all of them. |
| g7 | OK 1.00 |  | This one is about trust in mathematics. And the people who know the most about the new maths aren't saying. |
| g8 | BAD 0.80 | forty one thousand dollars → 41 000 | By Saturday, Bitcoin had fallen below $41,000 and no lock had been opened. |
| g9 | OK 1.00 |  | If that changes, we'll update the description below. |
| g10 | BAD 0.75 | siphon → syphon | This is Syphon Files. |
| i3 | BAD 0.63 | the fifth twenty twenty six → 5th 2026 | Everything here is as of December 5th, 2026. |
| t1 | BAD 0.70 | thirteen percent → 13; thirty five → 35 | Friday night, Bitcoin falls 13% in about 35 minutes. |
| t2 | BAD 0.77 | forty two thousand dollars → 42 000 | It touches its lowest price in almost three years, under $42,000. |
| t3 | OK 1.00 |  | Nobody hacked it. No key was stolen. No coin was taken. |
| t4 | OK 1.00 |  | and still, some of the people who built it had already sold. |
| t5 | OK 1.00 |  | For three days the world had been told that AI had found something, and nobody would say what. |
| t6 | OK 1.00 |  | Bitcoin has crashed like this before. Many times. And every time, it came back. |
| t7 | OK 1.00 |  | So this week, people asked a different question. |
| t8 | OK 1.00 |  | Is this time the same? |

43 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a5 | It@0.0s p0.48 |
| a8 | Then@0.0s p0.47, percent.@1.5s p0.35 |
| a16 | bitcoin@1.1s p0.58 |
| a19 | What@0.0s p0.47 |
| a20 | mass@7.7s p0.50 |
| b1 | Bitcoin,@0.6s p0.54 |
| b6 | the@0.6s p0.54, in@7.9s p0.37 |
| b7 | Bitcoin,@4.6s p0.45 |
| c1 | CSIR@2.5s p0.55 |
| c5 | Eight@0.0s p0.53 |
| c7 | there@5.3s p0.32 |
| c8 | do@1.0s p0.19 |
| c9 | Assume@2.5s p0.52 |
| d5 | I@1.6s p0.02 |
| d6 | Markets@4.0s p0.53 |
| d9 | Bitcoin@1.5s p0.51 |
| d12 | Open@3.4s p0.34, AI@3.7s p0.23 |
| d13 | nine@1.1s p0.48, post@3.8s p0.12 |
| e4 | moves@5.6s p0.46, Bitcoin.@6.3s p0.55 |
| e6 | bitcoin.@4.8s p0.49 |
| f1 | bitcoin@0.7s p0.56 |
| f4 | Bitcoin@5.0s p0.45 |
| f7 | to@2.1s p0.52, Bitcoin@2.9s p0.47 |
| g3 | Bitcoin@2.3s p0.53 |
| i3 | 5th,@1.8s p0.50 |
| t2 | It@0.0s p0.58 |
| t3 | Nobody@0.0s p0.53 |
| t4 | and@0.0s p0.60 |

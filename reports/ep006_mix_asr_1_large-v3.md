# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | BAD 0.80 | thirteen → 13; the fifth twenty thirteen → five 2013 | 13 years ago today, on December 5, 2013, China's central bank told its banks to stay away from Bitcoin. |
| a2 | BAD 0.80 | a thousand dollars → one 000 | Bitcoin had just passed $1,000. Within weeks, it lost about half. |
| a3 | BAD 0.85 | mt → mount; withdrawals → with draws | Two months later, Mount Gox, the biggest exchange of its time, stopped with draws. Then it collapsed, |
| a4 | BAD 0.56 | twenty fifteen → 2015; two hundred dollars → 200; eighty five percent → 85 | By January 2015, Bitcoin was under $200, down about 85%. |
| a5 | OK 1.00 |  | It came back. Two years later, it set a new high. |
| a6 | BAD 0.82 | twenty seventeen → 2017; forty percent → 40 | September 2017. China bans token sales and orders its exchanges to close. Bitcoin drops about 40%. |
| a7 | BAD 0.71 | twenty thousand dollars → 20 000 | Three months later, it reached nearly $20,000. |
| a8 | BAD 0.60 | eighty four percent → 84 | Then it fell 84%. |
| a9 | BAD 0.89 | twenty twenty → 2020 | March 2020, a pandemic. Bitcoin loses about half its value in a day. |
| a10 | BAD 0.78 | twenty thousand dollars → 20 000 | By the end of that year, it was above $20,000. |
| a11 | BAD 0.75 | twenty twenty one → 2021 | May 2021. China bans mining. Bitcoin halves. |
| a12 | BAD 0.57 | twenty twenty two → 2022; fifteen thousand → 15 000; seventy seven percent → 77 | November 2022. FTX collapses. Bitcoin falls to about 15,000. Down 77%. |
| a13 | BAD 0.88 | sixteen → 16 | 16 months later, it set a new record. |
| a14 | BAD 0.74 | the first → one; four hundred and eighty six → 486 | One website keeps count. As of December 1, Bitcoin had been declared dead 486 times. |
| a15 | OK 1.00 |  | The most frequent name on that list is Peter Schiff, the gold investor. |
| a16 | OK 1.00 |  | This week he wrote that bitcoin holders expect it to come back, as it always has. And that this time, they should sell. |
| a17 | OK 1.00 |  | So what is different this time? Not the size of the fall. |
| a18 | BAD 0.63 | twenty twenty five → 2025; a hundred and twenty six thousand dollars → 126 000; twenty eighteen → 2018; twenty twenty two → 2022 | From its peak in October 2025, near $126,000, Bitcoin is down about two-thirds. In 2018 and 2022, it fell further. |
| a19 | OK 1.00 |  | What is different is the target. |
| a20 | CHECK 0.96 | maths → mass | Every crash before this one hit something around Bitcoin. An exchange. A government. A fraud. This time, the fear was about the mass that guards every coin. |
| b1 | OK 1.00 |  | To spend a Bitcoin, you sign with a private key. Anyone can check that signature against your public key. |
| b2 | OK 1.00 |  | Going from the private key to the public key is easy, going back is believed to be impossible. Bitcoin's security rests on that one-way door. |
| b3 | OK 1.00 |  | For years the threat to that door had one name. Quantum computers. Machines that don't yet exist at the size needed. |
| b4 | BAD 0.82 | twenty twenty six → 2026 | In the autumn of 2026, a second name appeared. AI. |
| b5 | BAD 0.86 | openai → open ai; nineteen seventies → 1970s | In November, Anthropic and Open AI each published a claimed proof of a problem mathematicians had worked on since the 1970s. |
| b6 | BAD 0.88 | the twenty fifth → 25; aaronson → aronson | On November 25, the computer scientist Scott Aronson wrote that he was virtually certain the AI labs were sitting on bombshells. In cryptography, |
| b7 | OK 1.00 |  | Two days later, the investor Chamath Palihapitiya, who once predicted a million dollar bitcoin, asked in an essay whether it would inevitably go to zero. |
| b8 | OK 1.00 |  | Adam Back, whose work is cited in the Bitcoin white paper, answered in six words. |
| b9 | CHECK 0.92 | the thirtieth → 30 | On November 30, Anthropic published four papers, a theoretical attack on the maths behind the new post-quantum standards. |
| b10 | OK 1.00 |  | In its own words, the results do not have practical, real-world consequences for today's security systems. |
| b11 | OK 1.00 |  | Almost nobody quoted that sentence. |
| c1 | BAD 0.84 | the second → two; cisa → csa | December 2, the NSA, CSA, and the White House's Cyber Office, publish a joint statement. |
| c2 | OK 1.00 |  | American AI companies, it says, have disclosed discoveries that impact the security of some cryptography currently in use. |
| c3 | OK 1.00 |  | It names no algorithm, and it adds that these advances do not present an immediate and widespread threat. |
| c4 | OK 1.00 |  | The NSA tells the owners of national security systems to move to post-quantum cryptography. Immediately. |
| c5 | OK 1.00 |  | Eight of the biggest technology companies back the guidance in a joint statement. |
| c6 | OK 1.00 |  | That evening, California time, Cloudflare's chief executive, Matthew Prince, starts answering questions on X. |
| c7 | OK 1.00 |  | Asked whether AI had cracked RSA, the encryption behind the padlock in your browser, he replies there are things worse than that. He later deleted it. |
| c8 | OK 1.00 |  | Then he writes, do not ignore this. Yes, we were briefed on something. Yes, it's a big deal. |
| c9 | OK 1.00 |  | Asked which systems were affected he wrote, Assume anything that uses RSA or elliptic curve cryptography. |
| c10 | OK 1.00 |  | Bitcoin signs every transaction with elliptic curves. |
| d1 | BAD 0.58 | the third → three; fourteen percent → 14; fifty thousand eight hundred dollars → 50 800 | Thursday, December 3, Bitcoin falls as much as 14% to about $50,800. |
| d2 | CHECK 0.94 | bit paine → bitpain | Bitpain, a well-known Bitcoin advocate, writes that he has sold roughly half of his Bitcoin. He says he feels morally obligated to tell his followers. |
| d3 | OK 1.00 |  | Minutes later, Hunter Beast replies. |
| d4 | BAD 0.90 | bip three sixty → bip360 | He is a co-author of BIP360, the proposal written to protect Bitcoin from exactly this kind of attack. |
| d5 | OK 1.00 |  | I'll be honest," he writes, I just sold also. I live on Bitcoin, and I can't risk the volatility. |
| d6 | OK 1.00 |  | Two days later, he added that he had no secret information. Markets are irrational, he wrote, and his bills are priced in dollars. |
| d7 | CHECK 0.95 | seventeen → 17 | On the blockchain, something else starts to move. Coins mined in Bitcoin's earliest days. Untouched for about 17 years. |
| d8 | CHECK 0.96 | thousand → 000 | Their owners shift them to addresses that keep the public key hidden. Nearly 3,000 coins in a day by Hunter Beast's count. Why now? he asks. |
| d9 | OK 1.00 |  | Elon Musk posts that your Bitcoin is safe. For now, with a laughing emoji, |
| d10 | OK 1.00 |  | Michael Saylor writes that no practical AI or quantum attack on Bitcoin's cryptography has been publicly demonstrated. |
| d11 | OK 1.00 |  | Peter Schiff asks how that digital gold is working out. |
| d12 | CHECK 0.90 | two thousand and forty eight → 2048 | That day, the Financial Times reports that the discoveries came from OpenAI and Anthropic, and that, according to two people familiar with them, they did not break RSA 2048. |
| d13 | OK 1.00 |  | That evening, nine Bitcoin developers publish a joint statement, post-quantum signatures are now their top priority. |
| e1 | BAD 0.62 | fifty thousand dollars → 50 000 | Friday. Bitcoin breaks below $50,000. |
| e2 | BAD 0.70 | thirteen percent → 13; thirty five → 35; forty two thousand → 42 000 | In the evening, New York time it falls about 13% in roughly 35 minutes. Under 42,000. |
| e3 | CHECK 0.96 | dollars → ∅ | Close to $4 billion of leveraged bets are liquidated in a day. |
| e4 | CHECK 0.91 | labelled → labeled; fifty → 50 | Saturday morning, one more alert. A wallet labeled Satoshi Nakamoto by the analytics firm Arkham moves 50 Bitcoin. The price drops again. |
| e4b | BAD 0.69 | forty one thousand dollars → 41 000; twenty twenty four → 2024 | By Saturday afternoon, Bitcoin is below $41,000, its lowest price since January 2024. |
| e5 | OK 1.00 |  | It wasn't Satoshi, a developer traced the coins to an early miner, and Cointelegraph reported that Arkham said its system had been hacked to add fake Satoshi labels. |
| e6 | CHECK 0.91 | eighty percent → 80 | The same day, the analyst Willy Woo told his subscribers he had sold 80% of his Bitcoin. |
| f1 | OK 1.00 |  | So what is Bitcoin actually doing about it? |
| f2 | CHECK 0.94 | bip three sixty → bip360 | BIP360, Hunter Beast's proposal, adds a new kind of output that does not reveal a public key until it is spent. It was added to Bitcoin's proposal repository in February. It is still a draft. |
| f3 | CHECK 0.95 | twenty twenty seven → 2027 | The nine developers, among them some of Bitcoin's best-known contributors, promised drafts by the end of January 2027. A post-quantum signature, a way to use it in Bitcoin's scripts, and at least one new type of output. |
| f4 | OK 1.00 |  | They are looking at hash-based signatures, the same family of maths that already secures Bitcoin mining. |
| f5 | CHECK 0.91 | sixty four → 64 | The catch is size. Today's signature is 64 bytes. The standard hash-based ones run to thousands. |
| f6 | OK 1.00 |  | and no upgrade can move a coin by itself, its owner has to move it. |
| f7 | CHECK 0.92 | and a half to → five | By different estimates, 6.5-7 million Bitcoin already have their public key on the blockchain, about a third of all coins. Around a million of them are attributed to Satoshi. |
| f8 | OK 1.00 |  | Nobody knows how many of their owners will ever move them. |
| f9 | OK 1.00 |  | Adoption, the developers wrote, will depend on Bitcoin's users, like any other proposal. |
| g1 | OK 1.00 |  | So, is this time the same? |
| g2 | OK 1.00 |  | Here is what's on the record, as of the date this video was made. |
| g3 | OK 1.00 |  | No one has publicly shown a way to recover a Bitcoin private key. Not with AI. Not with a quantum computer. |
| g4 | OK 1.00 |  | The US government says the discoveries are not an immediate and widespread threat. It has not said what they are. |
| g5 | OK 1.00 |  | The fix exists on paper. It does not exist on the network yet. |
| g6 | OK 1.00 |  | Every crash before this one was about trust in people. Exchanges, governments, founders. Bitcoin outlived all of them. |
| g7 | OK 1.00 |  | This one is about trust in mathematics. And the people who know the most about the new maths aren't saying, |
| g8 | BAD 0.80 | forty one thousand dollars → 41 000 | By Saturday, Bitcoin had fallen below $41,000. And no lock had been opened. |
| g9 | OK 1.00 |  | If that changes, we'll update the description below. |
| g10 | OK 1.00 |  | This is Siphon Files. |
| i3 | BAD 0.63 | the fifth twenty twenty six → five 2026 | Everything here is as of December 5, 2026. |
| t1 | BAD 0.70 | thirteen percent → 13; thirty five → 35 | Friday night, Bitcoin falls 13% in about 35 minutes. |
| t2 | BAD 0.77 | forty two thousand dollars → 42 000 | It touches its lowest price in almost three years, under $42,000. |
| t3 | OK 1.00 |  | Nobody hacked it, no key was stolen, no coin was taken. |
| t4 | OK 1.00 |  | And still, some of the people who built it had already sold. |
| t5 | OK 1.00 |  | For three days the world had been told that AI had found something. And nobody would say what. |
| t6 | OK 1.00 |  | Bitcoin has crashed like this before, many times, and every time, it came back. |
| t7 | OK 1.00 |  | So this week, people asked a different question. |
| t8 | OK 1.00 |  | Is this time the same? |

40 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a3 | Mount@0.9s p0.37, draws.@4.3s p0.54 |
| a11 | May@0.0s p0.47 |
| a16 | bitcoin@1.0s p0.46 |
| b1 | Bitcoin,@0.5s p0.55 |
| b7 | dollar@4.2s p0.19 |
| b8 | white@2.4s p0.47 |
| c1 | CSA,@2.1s p0.59 |
| c5 | Eight@0.0s p0.57 |
| c7 | there@5.1s p0.46 |
| c8 | do@0.8s p0.47 |
| c9 | Assume@2.1s p0.55 |
| d1 | %@3.5s p0.42 |
| d5 | I@1.3s p0.01, I@2.7s p0.56 |
| d8 | 3@3.7s p0.51, Why@6.7s p0.24 |
| d13 | post@3.3s p0.59 |
| e4 | Bitcoin.@6.1s p0.52 |
| e6 | Bitcoin.@4.7s p0.58 |
| f4 | Bitcoin@4.9s p0.54 |
| f7 | Bitcoin@2.7s p0.53 |
| t4 | And@0.0s p0.59 |

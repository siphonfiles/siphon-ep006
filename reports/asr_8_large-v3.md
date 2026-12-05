# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| d9 | OK 1.00 |  | Elon Musk posts that your Bitcoin is safe. For now, with a laughing emoji. |
| d10 | OK 1.00 |  | Michael Saylor writes that no practical AI or quantum attack on Bitcoin's cryptography has been publicly demonstrated. |
| d11 | OK 1.00 |  | Peter Schiff asks how that digital gold is working out. |
| d12 | CHECK 0.90 | two thousand and forty eight → 2048 | That day, the Financial Times reports that the discoveries came from OpenAI and Anthropic, and that, according to two people familiar with them, they did not break RSA 2048. |
| d13 | OK 1.00 |  | That evening, nine Bitcoin developers publish a joint statement, post-quantum signatures are now their top priority. |
| e1 | BAD 0.62 | fifty thousand dollars → 50 000 | Friday. Bitcoin breaks below $50,000. |
| e2 | BAD 0.70 | thirteen percent → 13; thirty five → 35; forty two thousand → 42 000 | In the evening, New York time, it falls about 13% in roughly 35 minutes, under 42,000. |
| e3 | CHECK 0.96 | dollars → ∅ | Close to $4 billion of leveraged bets are liquidated in a day. |
| e4 | CHECK 0.91 | labelled → labeled; fifty → 50 | Saturday morning one more alert a wallet labeled Satoshi Nakamoto by the analytics firm Arkham moves 50 Bitcoin the price drops again |
| e5 | OK 1.00 |  | It wasn't Satoshi, a developer traced the coins to an early miner, and Cointelegraph reported that Arkham said its system had been hacked to add fake Satoshi labels. |
| e6 | CHECK 0.91 | eighty percent → 80 | The same day, the analyst Willy Woo told his subscribers he had sold 80% of his Bitcoin. |
| f1 | OK 1.00 |  | So what is Bitcoin actually doing about it? |
| f2 | CHECK 0.91 | bip three sixty → b i p 360 | B.I.P 360, Hunter Beast's proposal, adds a new kind of output that does not reveal a public key until it is spent. It was added to Bitcoin's proposal repository in February. It is still a draft. |
| f3 | BAD 0.87 | pieter wuille → peter wooller; twenty twenty seven → 2027; bitcoin's → bitcoin | The nine developers, among them Peter Wooller and Matt Corallo, promised drafts by the end of January 2027. A post-quantum signature, a way to use it in Bitcoin scripts, and at least one new type of output. |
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
| g7 | OK 1.00 |  | This one is about trust in mathematics, and the people who know the most about the new maths aren't saying |
| g8 | BAD 0.79 | forty two thousand dollars → 42 000 | Friday night, Bitcoin fell under $42,000, and no lock had been opened. |
| g9 | OK 1.00 |  | If that changes, we'll update the description below. |
| g10 | OK 1.00 |  | I'm Thomas Archer, this is Siphon Files. |

11 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| e4 | one@1.3s p0.45, a@2.1s p0.20, Bitcoin@7.1s p0.49 |
| f2 | 360,@0.8s p0.30 |
| f6 | and@0.0s p0.42 |

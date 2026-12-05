# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| b7_s3 | OK 1.00 |  | Two days later, the investor, Chamath Palihapitiya, who once predicted a million-dollar Bitcoin, asked in an essay whether it would inevitably go to zero. |
| b7r_s3 | BAD 0.81 | chah mahth pah lee hah pee tee yah → chamath palihapiti yaw | Two days later, the investor Chamath Palihapiti Yaw, who once predicted a million-dollar Bitcoin, asked in an essay whether it would inevitably go to zero. |
| b7_s7 | OK 1.00 |  | Two days later, the investor Chamath Palihapitiya, who once predicted a million-dollar bitcoin, asked in an essay whether it would inevitably go to zero. |
| b7r_s7 | BAD 0.81 | chah mahth pah lee hah pee tee yah → chamath palihapiti yaw | Two days later, the investor Chamath Palihapiti Yaw, who once predicted a million-dollar Bitcoin, asked in an essay whether it would inevitably go to zero. |
| b7_s11 | OK 1.00 |  | Two days later, the investor Chamath Palihapitiya, who once predicted a million-dollar bitcoin, asked in an essay whether it would inevitably go to zero. |
| b7r_s11 | BAD 0.82 | chah mahth pah lee hah pee tee yah → chamath palihapitiya | Two days later, the investor Chamath Palihapitiya, who once predicted a million-dollar Bitcoin, asked in an essay whether it would inevitably go to zero. |
| c10_s3 | BAD 0.80 | bitcoin's → bitcoin | Bitcoin signatures use elliptic curves. |
| c10_s7 | OK 1.00 |  | Bitcoin's signatures use elliptic curves. |
| c10_s11 | OK 1.00 |  | Bitcoin's signatures use elliptic curves. |
| f3_s3 | CHECK 0.95 | twenty twenty seven → 2027 | The nine developers among them some of Bitcoin's best-known contributors, promised drafts by the end of January 2027. A post-Quantum signature, a way to use it in Bitcoin's scripts, and at least one new type of output. |
| f3_s7 | CHECK 0.95 | twenty twenty seven → 2027 | The nine developers, among them some of Bitcoin's best-known contributors, promised drafts by the end of January 2027. A post-quantum signature, a way to use it in Bitcoin's scripts, and at least one new type of output. |
| f3_s11 | CHECK 0.95 | twenty twenty seven → 2027 | The nine developers, among them some of Bitcoin's best-known contributors promised drafts by the end of January 2027, a post-quantum signature, a way to use it in Bitcoin's scripts, and at least one new type of output. |

7 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| b7r_s3 | Yaw,@3.7s p0.40 |
| b7r_s7 | Yaw,@3.2s p0.39 |
| b7_s11 | bitcoin,@5.0s p0.47 |

# Bitcoin Transaction Economics Lab — market and system specification v2

## Ideal customer profile
Bitcoin wallet, custody and payment engineering leads with transaction-cost or PSBT integration backlog; Lightning teams with channel/payment test work; open-source maintainers seeking funded peer review.

## Commercial offer and unit economics
Paid wallet or transaction-engineering milestone; separate grant-funded protocol research. Proposed fixed-scope engineering from US$2,490; not an accepted quote. Verify buyer scope, authority, actual budget and direct delivery costs before contracting; record fees less direct costs and founder labor. No assumed revenue or requirement to wait for productization.

## Benchmarks and source reuse — 2026-12-05
- [Bitcoin Core developer notes](https://github.com/bitcoin/bitcoin/blob/master/doc/developer-notes.md): Regtest functional tests. Documented reference, not measured parity.
- [Bitcoin Optech](https://bitcoinops.org/en/topics/): Wallet and protocol development. Documented reference, not measured parity.
- [BIP141](https://github.com/bitcoin/bips/blob/master/bip-0141.mediawiki): Weight accounting. Documented reference, not measured parity.
- [Lightning BOLTs](https://github.com/lightning/bolts): Protocol interoperability. Documented reference, not measured parity.
- [OpenSats](https://opensats.org/apply): Funded public-good route. Documented reference, not measured parity.

## System architecture
Pinned Core release and regtest → serialized transaction observations → fee/weight scenario comparisons → reviewable test evidence → wallet integration or upstream contribution. Never infer consensus validity from supplied sizes.

## Acceptance metrics
Exact virtual bytes, fee difference under identical feerate, number of transactions and outputs, regtest reproducibility and independently checked upstream feedback.

## Current workbench
Run `python workbench.py fixtures/workbench.json` and `python -m unittest discover -s tests -v`. Inputs are synthetic evidence; no live execution is claimed.

## Production qualification
Build pinned Core in isolated CI; create equivalent batch vs individual transactions on regtest, compare actual serialized weight and fees, retain exact commands and receipts. Investigate PSBT and PQC signature overhead independently. Verify upstream revision and license. Use existing execution infrastructure; no speculative paid service. Buyer response, contract, delivery and cash are distinct.

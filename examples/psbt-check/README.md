# Inspect an unsigned and signed Bitcoin PSBT offline

[Frozenkrill issue #42](https://github.com/planktonlabs/frozenkrill/issues/42) asks for unfunded files people can inspect before they use the wallet signing workflow. [Frozenkrill's signing instructions at the reviewed commit](https://github.com/planktonlabs/frozenkrill/blob/198c7c4e1bd44ee6fa91405a79655599748da1e8/README.md#signing-a-psbt-partially-signed-bitcoin-transaction) describe running the signer with a wallet and a PSBT from another application. The steps below let you inspect a before and after pair with no wallet, private keys, funds, or Bitcoin node.

## Reproduce the comparison

1. Open the [BitTool Bitcoin signing guide](https://bittool.com/docs/signing/bitcoin/) and find its synthetic Native SegWit and Taproot examples. For each example, save the first Base64 block as the before file and the second block as the after file. Use the filenames shown below. Keep only the Base64 text in each file.
2. From the Chainwork repository root, install the pinned parser and run the comparisons. The install needs internet access. The comparisons run offline.

```sh
python3 -m pip install --require-hashes --target .psbt-deps \
  -r examples/psbt-check/requirements.txt
PYTHONPATH=.psbt-deps python3 examples/psbt-check/compare.py segwit-before.psbt segwit-after.psbt
PYTHONPATH=.psbt-deps python3 examples/psbt-check/compare.py taproot-before.psbt taproot-after.psbt
```

## Observed results

Both pairs retained byte-for-byte identical unsigned transactions. The fee, computed from the input amounts embedded in the PSBTs, stayed at 1,000 sats in both examples.

| Example | Output amounts in order | Signature field added by the signed example |
| --- | --- | --- |
| Native SegWit | 60,000 and 39,000 sats | One ECDSA partial signature |
| Taproot key path | 49,000 sats | One Taproot key signature |

As a cross-check, comparing the SegWit before file with the Taproot after file reported different unsigned transactions and exited with status 1.

This compares the transaction bytes, declared fees, and presence of signature fields in PSBT v0 files. It does not verify signatures, verify the input amounts against the blockchain, or exercise Frozenkrill signing. The example files are synthetic and intended only for inspection.

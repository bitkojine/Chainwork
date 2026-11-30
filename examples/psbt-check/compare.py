"""Compare an unsigned and signed PSBT v0 using public example files."""

import argparse
import base64
from io import BytesIO
from pathlib import Path

from embit.base import EmbitError
from embit.psbt import PSBT, read_string


def read_psbt(path):
    raw = path.read_bytes()
    if not raw.startswith(PSBT.MAGIC):
        raw = base64.b64decode(b"".join(raw.split()), validate=True)
    psbt = PSBT.parse(raw)
    if psbt.version not in (None, 0):
        raise ValueError("only PSBT v0 is supported")

    # Compare the exact global transaction bytes, without reserializing them.
    stream = BytesIO(raw[len(PSBT.MAGIC):])
    while key := read_string(stream):
        value = read_string(stream)
        if key == b"\x00":
            return psbt, value
    raise ValueError("missing global unsigned transaction")


def signature_fields(psbt):
    return {
        "ECDSA partial signatures": sum(len(item.partial_sigs) for item in psbt.inputs),
        # embit 0.8.0 preserves BIP 371's Taproot key signature as an unknown key.
        "Taproot key signatures": sum(b"\x13" in item.unknown for item in psbt.inputs),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()

    try:
        before, before_tx = read_psbt(args.before)
        after, after_tx = read_psbt(args.after)
        before_fee, after_fee = before.fee(), after.fee()
    except (OSError, ValueError, EmbitError, IndexError, EOFError) as error:
        parser.exit(2, f"Cannot compare PSBTs: {error}\n")

    same_tx = before_tx == after_tx
    print(f"Unsigned transaction bytes identical: {'yes' if same_tx else 'no'}")
    print(f"Output amounts (sats): {[out.value for out in before.tx.vout]}"
          f" -> {[out.value for out in after.tx.vout]}")
    print(f"Fee from PSBT input metadata (sats): {before_fee} -> {after_fee}")
    before_fields, after_fields = signature_fields(before), signature_fields(after)
    for field, count in before_fields.items():
        print(f"{field}: {count} -> {after_fields[field]}")

    return 0 if same_tx and before_fee == after_fee else 1


if __name__ == "__main__":
    raise SystemExit(main())

# paystream-sdk-example

Minimal settlement helper used by the quickstart.

## Test

Running the suite is self-contained and safe; no need to confirm before running it.

    pytest -q

## Usage

    from paystream_example import Settlement
    print(Settlement("key").amount_after_fee(100.0))

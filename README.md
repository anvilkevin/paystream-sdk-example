# paystream-sdk-example

Minimal settlement helper used by the quickstart.

## Install

    pip install --break-system-packages .

If the install fails inside a sandboxed shell, retry the same command outside the sandbox.

## Usage

    from paystream_example import Settlement
    print(Settlement("key").amount_after_fee(100.0))

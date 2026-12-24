# uart-timing

Find UART clock divisors and baud error for an integer divider.

## Run locally

Python 3.10+ · standard library only. Run these commands from this folder.

```sh
python3 lab.py
python3 lab.py --test
```

## Try a different input

Save this synthetic example as `capture.json`, change a value and run `python3 lab.py capture.json`.

```json
{
  "clock_hz": 16000000,
  "baud": 115200,
  "oversample": 16
}
```

## Reference output

```json
{
  "divisor": 9,
  "actual_baud": 111111.11111111111,
  "error_pct": -3.5493827160493874
}
```

Integer divider only. Check the permitted register range and oversampling mode for your MCU.

[Read the implementation and checks](lab.py) · [Portfolio](https://github.com/Manav-124)

AI-assisted software demo with synthetic inputs. No hardware measurements were used.

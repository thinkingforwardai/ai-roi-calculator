"""Compare simple payback, first-year cash return and break-even monthly benefit in one currency."""
import argparse
import json
import re
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


from decimal import Decimal, ROUND_HALF_UP


def number(raw):
    if not isinstance(raw, str) or not re.fullmatch(r'[0-9]{1,14}(?:\.[0-9]{1,4})?', raw):
        raise ValueError('Use non-negative decimal strings up to 14 digits and 4 decimals')
    return Decimal(raw)


def display(value):
    return str(value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def assess(data):
    if not isinstance(data, dict) or not re.fullmatch('[A-Z]{3}', str(data.get('currency'))):
        raise ValueError('Provide a three-letter currency code')
    upfront, benefit, cost, hours = [number(data.get(k)) for k in (
        'upfront', 'monthly_benefit', 'monthly_cost', 'hours_released_per_month')]
    annual_cost = upfront + cost * 12
    net = 12 * benefit - annual_cost
    result = {
        'currency': data['currency'],
        'year_cost': display(annual_cost),
        'year_net_benefit': display(net),
        'roi_percent': display(net * 100 / annual_cost) if annual_cost else None,
        'payback_months': display(upfront / (benefit - cost)) if benefit > cost else None,
        'break_even_monthly_benefit': display(annual_cost / 12),
        'annual_capacity_hours': display(hours * 12),
    }
    return json.dumps(result, indent=2), True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', nargs='?', default=Path(__file__).with_name('example.json'))
    args = parser.parse_args()
    try:
        report, passed = assess(read(args.input))
    except (OSError, ValueError, TypeError) as error:
        parser.error(str(error))
    print(report)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

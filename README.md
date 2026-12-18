# AI ROI Calculator

Compare simple payback, first-year cash return and break-even monthly benefit in one currency.

A local tool from [Thinking Forward](https://thinkingforward.ai/). Python 3.10 or later. No packages, API keys, model calls or telemetry.

## Try it

```sh
git clone https://github.com/thinkingforwardai/ai-roi-calculator.git
cd ai-roi-calculator
python3 tool.py
```

Enter amounts as decimal strings in one currency. Use realised cash benefit before monthly operating costs. Keep released employee hours separate. The model assumes constant month-end flows over 12 months and excludes tax, financing, discounting and residual value. Simple payback can be fractional. A null result means the ratio is undefined or positive investment cannot be recovered.

## Example output

```text
{
  "currency": "AED",
  "year_cost": "150000.00",
  "year_net_benefit": "30000.00",
  "roi_percent": "20.00",
  "payback_months": "9.00",
  "break_even_monthly_benefit": "12500.00",
  "annual_capacity_hours": "480.00"
}
```

## Use your own data

Copy [example.json](example.json) to a location outside this checkout. Keep identifiers anonymous. Run from the repository root.

```sh
python3 tool.py ../input.json
python3 -m unittest discover -s tests
```

Exit code 2 means invalid input. A valid run returns 0.

## Resources

- [How to Measure AI ROI](https://thinkingforward.ai/knowledge/measure-ai-roi/)
- [Service catalog and industry sources](https://thinkingforward.ai/agents/catalog.json)
- [MIT license](LICENSE)

The examples illustrate the method. Verify assumptions with the people who operate the workflow.

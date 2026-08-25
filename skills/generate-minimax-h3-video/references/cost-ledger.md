# Cost ledger

Keep four cost classes separate:

1. **Marginal render cost**: electricity, credits, or a visible per-job charge.
2. **Subscription allocation**: monthly price multiplied by the share of plan usage attributable to the job.
3. **Hardware allocation**: purchase price divided by expected productive lifetime, multiplied by measured render time.
4. **Retry cost**: all failed or discarded generations required to obtain the selected sample.

## Local formula

```text
electricity_cost = average_system_kw × render_hours × electricity_price_per_kwh
hardware_allocation = workstation_cost × render_hours / productive_lifetime_hours
local_total = electricity_cost + hardware_allocation + retry_cost
```

Report both electricity-only and allocated totals because hardware lifetime is an assumption.

## Subscription formula

When the UI shows no per-job price:

```text
subscription_allocation = monthly_subscription_price × job_usage_units / monthly_included_units
```

If included units are unknown, report `included in subscription; exact per-job allocation unavailable` and show the current monthly plan price separately. Do not report zero cost.

## Credits

Record credit balance before and after the job or the visible generation price. Convert credits to currency only when the service publishes a current conversion. Include the screenshot and date.

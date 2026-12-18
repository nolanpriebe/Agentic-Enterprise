# Three independent project excerpts

For each product, a member qualifies for free delivery at 100 points, including exactly 100. Both checkout and the weekly email use this policy. Each example shows only the available files.

## Ash

```text
features/delivery/screen.py
    from web.checkout import qualifies
    show_badge = qualifies(customer.points)
web/checkout.py
    def qualifies(points):
        return points >= 100
jobs/weekly.py
    def include_offer(member):
        return member.points > 100
tests/test_checkout.py
    assert qualifies(110)
```

## Elm

```text
packages/delivery/__init__.py
    def qualifies(points):
        return points >= 100
packages/delivery/test_public.py
    from delivery import qualifies
    assert qualifies(100) and not qualifies(99)
web/checkout.py
    from delivery import qualifies
    show_badge = qualifies(customer.points)
jobs/weekly.py
    from delivery import qualifies
    include_offer = qualifies(member.points)
```

## Oak

```text
routes.yml
    /checkout: shipping_handler
```

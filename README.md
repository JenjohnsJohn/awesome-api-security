# Awesome API Security

Check that response fields match a public schema.

## Decision

A list of permitted fields keeps new internal properties out of public representations. Removing a few named fields requires revisiting every response when the underlying object changes. Authorize the record separately.

## Reading path

1. [Review REST boundaries](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
2. [Enforce authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
3. [Validate inputs](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def public_item(row):
    if type(row.get("id")) is not int or type(row.get("label")) is not str:
        return None
    return {"id": row["id"], "label": row["label"]}

assert public_item({"id":1,"label":"A","internal":True}) == {"id":1,"label":"A"}
assert public_item({"id":True,"label":"A"}) is None
assert public_item({}) is None
```

## Limitations

Synthetic flat records only. This exercise cannot decide ownership or visibility. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

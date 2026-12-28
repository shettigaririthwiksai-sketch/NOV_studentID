# SQLMap evidence review

The supplied records are condensed evidence summaries, not raw scanner output. No payload replay or live testing was performed.

| Record | Supported conclusion | Uncertainty / limitation | Defensive follow-up |
|---|---|---|---|
| S01 `products?id=12` | The report flags a potential SQL-injection signal. Code review independently states that `id` is concatenated into the database query; this is an unsafe query-construction pattern. | Variable baseline latency and an HTTP 200 response do not confirm SQL injection or exploitability. No independent confirmation is supplied. | Replace concatenation with a bound parameter, validate the identifier as the expected type, and run ordinary local acceptance tests. |
| S02 `search?q=notebook` | Scanner requests returned HTTP 401. | No authenticated baseline was established, so the route's behavior and injection status cannot be assessed from this evidence. | Establish an authorized authenticated test baseline in a controlled environment, then review query handling. |
| S03 `legacy?id=2` | Scanner requests returned HTTP 404 and the route handler was not reached in the supplied evidence. | This is not evidence that the parameter is safe or vulnerable; the handler was not evaluated. | Confirm route existence and routing configuration from local application documentation/code before any further authorized review. |

## Safe parameterized product lookup

SQL template:

```sql
SELECT product_id, product_name, price
FROM products
WHERE product_id = ?;
```

Separately bound input (example using Python DB-API):

```python
product_id = 12  # validated integer from trusted application input
cursor.execute(
    "SELECT product_id, product_name, price FROM products WHERE product_id = ?",
    (product_id,)
)
```

The `?` is a placeholder. The value is passed separately as a parameter; it is not concatenated into SQL text.

## Local acceptance checks

1. **Valid input:** with a local fixture product whose `product_id` is integer `12`, execute the parameterized lookup with `(12,)`; expect only the fixture row for product 12 (or an empty result if the fixture is absent).
2. **Invalid input:** pass a non-integer value such as `"not-an-integer"` through integer validation; expect validation rejection before query execution and no SQL string construction from the value.

These are defensive acceptance checks, not attack payloads. No live vulnerability is established by the supplied packet.

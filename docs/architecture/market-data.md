# Market Data

Market data providers implement a common interface:

- `list_instruments`
- `get_latest_quote`
- `get_candles`
- `get_trading_calendar`

Provider responses are normalized before storage. Provider-specific response shapes must not leak into order execution or portfolio logic. Sync runs record provider, status, start and finish times, and error details.

Trading logic should reject or warn when quote freshness exceeds the configured threshold.

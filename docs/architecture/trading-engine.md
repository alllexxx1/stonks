# Trading Engine

MVP order execution supports market buy and sell orders.

Order placement must include an idempotency key. The backend validates the instrument, quote freshness, available cash or quantity, and then updates orders, trades, cash, positions, and ledger entries in one transaction.

Rejected orders are stored with rejection reasons but do not mutate cash or positions. Trades and ledger entries are immutable audit artifacts.

# Money, game state, and realtime

## Enforce business invariants

Calculate price, currency, discounts, taxes, permissions, balances, and eligibility from trusted state. Bind product, account, quantity, and operation to an immutable intent. Represent money with the correct currency precision. Use a transaction with a conditional write, constraint, lock, or version check to prevent overspending and duplicate grants. Disable duplicate clicks for usability but enforce uniqueness on the server.

Scope idempotency keys to the actor and operation. Bind them to the original payload. Return the prior result on a true retry and reject conflicting reuse. Persist state changes and reliable delivery intent together. Deduplicate downstream consumers and bound retries. On an ambiguous provider timeout, reconcile before repeating a charge or grant.

## Payments

1. Create checkout on the backend. Bind provider identifiers to the local order and environment. Use the provider's supported SDK. A redirect or success page is presentation only.
2. Verify webhooks using the provider's signed representation, correct endpoint secret, and freshness rules. Stripe needs the unmodified raw body. Reject failures before processing. Match account, mode, object, amount, currency, and event type.
3. Durably store or enqueue a verified event before acknowledging it. Deduplicate event IDs and separately constrain the business effect. Process valid transitions even if delivery is delayed or out of order. Fetch authoritative state when local assumptions conflict.
4. Cover failed and pending payments, renewals, cancellations now or at period end, partial and full refunds, chargebacks, and reconciliation. Match entitlements to current paid status and policy. Keep an audit trail without payment credentials.

## Games and sockets

The authoritative server decides movement constraints, inventory, hits, cooldowns, trades, purchases, rewards, and match outcomes. Validate intent against current server state, elapsed time, ownership, sequence, and limits. Client prediction is provisional. Reconcile without double-applying events. Authenticate socket handshakes, use TLS, check browser origins, authorize each room and message, expire access on revocation, and isolate broadcasts by membership. Limit connections, message size, rate, queues, and idle lifetime. Clean up subscriptions on disconnect.

## Local tests

Run successful and rejected paths with fixtures or provider test mode. Exercise two simultaneous redemptions, a repeated form submission, invalid signatures, repeated events with different delivery IDs, delayed cancellation, a stale room membership, and reconnect after a reward. Assert final balances, ledger entries, entitlement state, notifications, and queued work. Include a worker interruption between accepting an event and applying it. Verify retries recover without duplication.

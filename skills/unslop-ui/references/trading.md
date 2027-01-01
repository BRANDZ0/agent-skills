# Ten offline checks for trading interfaces

Use for educational simulations and display QA. For a quiz, show one input case at a time, wait for the answer, then explain the units, result and limitation. For implementation run these fixtures against the actual displayed values. Keep real orders and account access out of the exercise.

Use decimal rates, label periods and currencies, preserve precision until display, and flag invalid or missing denominators. Keep fees, funding and slippage separate so each is counted once. Label estimates and historical data. Never present these examples as guaranteed outcomes or automatic trading decisions.

| Concept | Example input and expected display | Check |
|---|---|---|
| Expected value | 40% wins, net win 3, net loss magnitude 1. EV = .4 × 3 − .6 × 1 = +0.60 per trial | Show sample size and uncertainty |
| Kelly criterion | Binary model with p=.4 and net win/loss ratio b=3. p − (1−p)/b = .20, half fraction .10 | Explain sensitivity to estimation error. No universal default |
| Sharpe ratio | Mean daily excess return .001 and daily excess volatility .02 give .05 daily | Zero volatility is undefined. Annual scaling by square root of periods needs suitable return assumptions |
| Maximum drawdown | Equity 100, 120, 90, 110 gives worst signed drop 90/120 − 1 = −25% | Use the running peak. Recovery to 120 needs +33.33% |
| Stop-based sizing | Simulated equity 1000 × .01 divided by a 2-unit stop distance gives 5 units | Linear unit multiplier 1, before costs. Reject zero distance. Gaps can exceed planned loss |
| Funding | Signed long notional 2000 × .0001 gives .20 paid for one positive-rate interval | Reverse cash flow for short or negative rate. Verify venue timing |
| Futures basis | Futures 102, spot 100, 30 days. Simple annualized basis = (102/100 − 1) × 365/30 = 24.33% | Require positive days. Excludes expenses and execution risk |
| Liquidation estimate | Toy isolated linear long with entry 100, leverage 10 and maintenance .005 gives 100 × (1 − 1/10 + .005) = 90.50 | Approximation only. Actual venue rules, margin tiers, collateral and fees control liquidation |
| Constant product swap | Reserves x=100, y=200, input 10. Fee-free output = 200 × 10/(100+10) ≈ 18.1818 | With input fee f use effective input 10 × (1−f) in both places. Retained fees can increase the reserve product |
| Impermanent loss | Full-range equal-value pool with relative price ratio r=2. 2√r/(1+r) − 1 ≈ −5.72% against holding | Before fees. At r=1 expect zero. Exclude concentrated liquidity |

Further reading — [Sharpe ratio assumptions](https://rpc.cfainstitute.org/research/financial-analysts-journal/2002/the-statistics-of-sharpe-ratios) and [Uniswap fees](https://developers.uniswap.org/docs/get-started/concepts/fees).

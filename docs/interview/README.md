# RZV backend interview pack

**Walkthrough flow:** an authenticated user claims the daily login reward with `POST /api/reward/daily-reward`. Use fictional user “Asha” and a fictional starting balance of 40 tokens; the successful example ends at 50. The repository shows the API and data path, but no UI implementation. The checkout had no tracked or untracked changes before this pack was added.

The newer screen-share deliverables are `RZV_Backend_Architecture.pdf` and `RZV_Private_Walkthrough_Notes.pdf`. Their editable masters are `RZV_Architecture_Source.html`, `RZV_Private_Notes_Source.html`, and `build_interview_pdfs.py`; four matching Mermaid sources are also included. The earlier daily-reward Mermaid files below remain as references for a different flow.

**Export check:** Chromium printed four architecture pages and two private-note pages at 960 x 540 PDF points (16:9). All six HTML print layouts were visually inspected at 1280 x 720; PDF page counts and extracted text were checked. A local PDF rasterizer was unavailable, so the PDF pages themselves could not be visually raster-checked. The existing tests were inspected but not run because they connect to a database and this task was read-only for application data.

## 1. Architecture and data flow — [architecture.mmd](architecture.mmd)

**30–60 second script:** “Asha wants to claim her daily tokens without getting paid twice. Her API client sends a bearer token to the Express endpoint. Authentication verifies the token and loads an active user from MongoDB. The controller passes that user to the reward service, where the UTC-day claim check and wallet credit happen. The service stores a CREDIT transaction and commits both writes in one MongoDB transaction, then sends a wallet-updated event that attempts to clear Redis admin caches. Express returns a small JSON reward result. The engineering tradeoff is that this keeps the claim path compact, while the in-process cache event is best-effort and the daily check is vulnerable to concurrent claims.”

**Likely questions**

1. **Where is authorization enforced?** The reward route uses `isAuthenticated`; it verifies the bearer JWT and fetches an active user. This endpoint has no role restriction.
2. **Is Redis required to claim?** No. The reward route does not use Redis middleware. Redis is used after commit for admin cache invalidation, and cache deletion skips if Redis is not ready.

**Open in interview:** `src/app.js:36-42` (route mount), `src/reward/reward.routes.js:6` (auth gate), `src/middlewares/auth.middleware.js:11-48` (token and user), `src/reward/reward.controller.js:12-19` (response), `src/reward/reward.service.js:11-41` (rule and transaction), `src/infrastructure/cache/cache.listener.js:4-7` and `src/infrastructure/cache/cache.service.js:3-6` (cache path).

## 2. One daily claim — [daily-reward-sequence.mmd](daily-reward-sequence.mmd)

**30–60 second script:** “Asha needs a clear answer when she claims her daily reward, including if she has already claimed it. After Express authenticates her, the service starts a MongoDB session and checks for a `DAILY_REWARD` entry in the current UTC day. If one exists, it aborts and the error handler returns HTTP 409. Otherwise it increments her wallet by 10, inserts a CREDIT entry, and commits. Only after commit does it emit the event for cache invalidation and return HTTP 200. The engineering tradeoff is that the check and writes are transactional, but the current exact-timestamp unique index does not guarantee one claim per UTC day under concurrent requests.”

**Likely questions**

1. **What happens if the ledger write fails?** The service aborts the transaction, so the wallet increment should roll back with it, assuming MongoDB transactions are supported by the deployed database.
2. **What happens on a second claim today?** The UTC-day lookup finds the earlier entry; `ALREADY_REWARDED_TODAY` maps to HTTP 409. This is a sequential duplicate check, not a proved concurrency-safe daily idempotency key.

**Open in interview:** `src/repositories/tokenTransaction.repository.js:6-31` (UTC window), `src/reward/reward.service.js:15-52` (session, failure, commit), `src/repositories/wallet.repository.js:43-52` (atomic increment), `src/repositories/tokenTransaction.repository.js:100-103` (ledger save in session), `src/middlewares/errorHandler.js:54-79` (409 mapping).

## 3. Data used by the claim — [daily-reward-data.mmd](daily-reward-data.mmd)

**30–60 second script:** “Asha’s claim depends on three MongoDB collections. Authentication reads `User` by the JWT subject and requires the account to be active. `Wallet.user` points to that user and is unique, giving one wallet per user; its balance starts at zero. Each `TokenTransaction.user` also points to the user, and the daily lookup filters by user, reason, and `createdAt`. The CREDIT amount is 10. The engineering tradeoff is that a compact transaction collection makes reward history easy to query, but its unique index on exact `createdAt` does not encode one reward per day.”

**Likely questions**

1. **What prevents negative balances?** The wallet schema declares `min: 0`; the debit repository also uses a `balance >= amount` query filter. This claim only credits. Schema `min` should not be presented as protection for every update path.
2. **Is the daily claim constraint in the database?** No. The unique compound index is `(user, reason, createdAt)`, where `createdAt` is an exact timestamp. A unique `(user, reason, UTC-day key)` would be a **proposed** improvement.

**Open in interview:** `src/models/User.js:31-40` (active status), `src/models/Wallet.js:3-20` (wallet key and balance), `src/models/TokenTransaction.js:3-44` (ledger fields and index), `src/repositories/user.repositories.js:67-69` (active user lookup), `src/repositories/wallet.repository.js:61-74` (debit guard, as comparison).

## Verified boundaries and caveats

- **MongoDB transactions:** The daily claim starts a Mongoose session, starts a transaction, passes the session to the lookup, increment and ledger save, then commits or aborts (`src/reward/reward.service.js:15-52`). Whether the configured MongoDB deployment supports multi-document transactions is **unverified** in this checkout.
- **Redis:** The server tries to connect at startup (`server.js:16-25`); a post-commit `WALLET_UPDATED` event invokes admin cache deletion (`src/reward/reward.service.js:33-38`, `src/infrastructure/cache/cache.listener.js:4-7`). Deletion skips if Redis is unavailable (`src/utils/cacheInvalidation.js:5-16`). This event is process-local and its async listener is not awaited by the claim response.
- **Idempotency:** The UTC-day lookup is present, but there is no dedicated idempotency key in this flow. The exact-timestamp unique index does not enforce one claim per day (`src/repositories/tokenTransaction.repository.js:6-31`, `src/models/TokenTransaction.js:37-44`). Concurrent claims deserve a separate test and a database-enforced day key before describing the flow as idempotent.
- **Observed code caveat:** The daily reward passes `sources: 'reward'`, while the schema field is `source` (`src/reward/reward.service.js:24-30`, `src/models/TokenTransaction.js:25-29`). With Mongoose strict schema behavior, the stored source would use its `system` default; verify at runtime before promising reward source attribution.
- **Missing wallet caveat:** `incrementBalance` can return `null`, and the service does not check that result before creating the transaction (`src/repositories/wallet.repository.js:43-52`, `src/reward/reward.service.js:22-31`). Avoid claiming the code guarantees a wallet exists.
- **Deployment diagram omitted:** `Dockerfile:1-11` describes one Node container, while `server.js:16-31` and `src/config/db.js:8-17` show external Redis and MongoDB connections. There is no checked-in deployment topology or orchestration manifest that adds a useful boundary beyond the main diagram. Runtime hosting and MongoDB topology are **unverified**.

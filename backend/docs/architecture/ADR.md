# Manufacturing Intelligence Platform (MIP)

## Architecture Decision Records (ADR)

---

# ADR-001 — Time Standard

**Status:** Accepted

### Decision

* All timestamps are stored in UTC.
* Use timezone-aware datetime objects.
* Python standard:

```python
datetime.now(timezone.utc)
```

* SQLAlchemy standard:

```python
DateTime(timezone=True)
```

### Reason

* Support global deployment.
* Avoid timezone conversion issues.
* Compatible with cloud infrastructure.

---

# ADR-002 — Primary Key Strategy

**Status:** Accepted

### Decision

Every business table contains:

* Integer ID (Primary Key)
* UUID (Public Identifier)

### Reason

Integer:

* Fast indexing
* Efficient joins

UUID:

* Public API
* Secure identifier
* Distributed systems

---

# ADR-003 — Architecture Style

**Status:** Accepted

### Decision

Use Clean Architecture.

```text
API
↓

Service
↓

Repository
↓

Database
```

### Reason

* Separation of concerns
* Easy testing
* Easy maintenance
* Easy AI integration

---

# ADR-004 — Single Responsibility for Models

**Status:** Accepted

### Decision

Each model stores only its own data.

Example:

Company

✓ name

✓ tax_code

✗ machine_count

Reason:

Machine count belongs to Machine module.

---

# ADR-005 — Master Data Strategy

**Status:** Accepted

### Decision

Shared business data must be implemented as Master Data.

Examples:

* Industry
* Country
* Currency
* Language
* Unit
* Shift

Reason:

* Reusable
* Consistent
* AI-friendly

---

# ADR-006 — Multi-Tenant Strategy

**Status:** Accepted

### Decision

MIP supports two deployment modes.

Community Edition

* Shared Database
* company_id isolation

Enterprise Edition

* One Company
* One Database

Business logic must not depend on deployment mode.

---

# ADR-007 — Naming Convention

**Status:** Accepted

Tables:

Plural

Example:

companies

factories

machines

Classes:

PascalCase

Example:

Company

Factory

Fields:

snake_case

Example:

tax_code

created_at

API:

Plural

Example:

/companies

/factories

/machines

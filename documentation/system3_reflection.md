# System 3 Reflection: Multi-Source Synthesis

## 1. How does the system handle conflicting information?

The system preserves conflicting values instead of selecting one value
without sufficient evidence.

The revenue finding is classified as Contested:

- Annual Report (SRC001): ₹120 crore
- Financial News Report (SRC002): ₹135 crore

Both values are retained with their source names and source IDs.
The system does not calculate an average or assume that either source
is automatically correct.

## 2. How does the system preserve provenance?

Each finding includes its source ID, source name, and reported value.
This allows an investigator to identify where every reported value
originated.

For example, the revenue conflict can be traced to SRC001 and SRC002.

## 3. What happens when a source fails?

SRC004, the Industry Database, returns a connection timeout.

The system records the source ID, source name, failure status, and
error message under Failed Sources.

The failure does not stop synthesis of the other available sources.

## 4. How does the system handle missing information?

The Company Website does not disclose debt information.

The system classifies debt as Incomplete and does not invent or
estimate a value.

## 5. What does this demonstrate about reliable synthesis?

Reliable synthesis must preserve uncertainty rather than hide it.

The system distinguishes between information supported by multiple
sources, conflicting information, and unavailable information.
It also preserves source attribution and continues operating when
one source fails.

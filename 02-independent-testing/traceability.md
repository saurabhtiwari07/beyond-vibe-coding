# Requirement-to-test traceability

This map describes the supplied suite, not an additional set of tests. Parametrized functions expand to individual pytest cases.

| Test/function group | Cases | Requirement links |
| --- | ---: | --- |
| `test_public_signature_fr1_1_nfr1_2` | 1 | FR1.1, NFR1.2: public signature, annotations |
| `test_eligibility_fr1_2_fr1_4_fr1_5_fr3` | 14 | FR1.1–1.2, FR1.4–1.5, FR2.1–2.3, FR3.1–3.3, NFR2.2 |
| `test_unrounded_threshold_fr1_3` | 6 | FR1.2–1.5, NFR2.2 |
| `test_keyword_arguments_fr1_1` | 1 | FR1.1–1.2, FR1.4–1.5 |
| `test_reject_boolean_fr2_1` | 4 | FR2.1, FR2.5, NFR1.3, NFR2.2, NFR3.1–3.3 |
| `test_reject_non_integer_fr2_1_fr2_4` | 32 | FR2.1, FR2.4–2.5, NFR1.3, NFR2.2, NFR3.1–3.3 |
| `test_no_numeric_coercion_fr2_4_nfr3_1` | 2 | FR2.1, FR2.4–2.5, NFR1.3, NFR2.2, NFR3.1–3.3 |
| `test_reject_invalid_values_fr2_2_fr2_3` | 10 | FR2.2–2.3, FR2.5, NFR1.3, NFR2.2, NFR3.1–3.3 |
| `test_multiple_invalid_types_fr2_1_fr2_4` | 1 | FR2.1, FR2.4–2.5, NFR3.3 |
| `test_independent_calls_fr1_2` | 1 | FR1.2, FR1.4–1.5, FR2.3, FR2.5, constraint 6, NFR3.1–3.3 |
| `test_docstring_fr4_1` | 1 | FR4.1: objective markers |
| **Total** | **73** | |

### Human verification (not proven by pytest)

- FR4.1: documentation meaning, invalid-input conditions and fictional-policy statement.
- NFR1.1, NFR1.4: manual PEP 8, minimality and clarity.
- NFR1.3, NFR3.1: explicit runtime validation and no coercion or side effects in the implementation.
- FR2.5, NFR3.2: descriptive error messages; automated regex checks are screening, not definitive semantic judgment.
- NFR2.1, NFR2.2: adequacy of partitions and traceability; no finite suite establishes all possible inputs.
- NFR2.3, NFR2.4: test-first order and human approval are workflow evidence, not unit-test outcomes.
- Constraints: tool usage, local scope, dependency and layout restrictions require inspection.

The requirements document says requirements are verifiable with pytest, but these manual/process aspects must be evaluated through review and artifacts as well. The reference solution's generic docstring exception description can be made more explicit; the authentic code is intentionally preserved, not silently polished.

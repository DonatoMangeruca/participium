# Product Breakdown Structure (PBS)

| ID | Deliverable | Type  | Notes |
|:---|:------------|:--------------------------------------------------|:------|
| X# |             |                                                  |       |


---

# Work Breakdown Structure (WBS)

### WBS with traceability to PBS
| ID  | Work package                                   | Traced PBS outputs (IDs) |
|-----|-----------------------------------------------|--------------------------|
| 1   | Project management (startup and planning)     | D1, D9, I1               |
| 2   | Requirements collection and analysis          | D1, D2                   |
| 3   | Architecture                                  | D3, D4, I3               |
| 3.1 | API design                                    | D4                       |
| 3.2 | Framework and technologies selection          | D3                       |
| 3.3 | Integration between backend and frontend      | D3                       |
| 4   | Development                                   | D8, S1, S2, S3, S4, S5, S7, S8, S9, I3 |
| 4.1 | Database implementation                       | I3                       |
| 4.2 | Backend development                           | S2, S3, S4, S7           |
| 4.3 | Frontend development                          | S1, S5, S8, S9           |
| 5   | Media storage                                 | I5, I4                   |
| 6   | System integration                            | D6, I1                   |
| 6.1 | Integration of system components              | S1, S2                   |
| 6.2 | Functional testing                            | D6                       |
| 7   | Quality assurance                             | D6, I5                   |
| 7.1 | Logging verification                          | I5                       |
| 7.2 | System quality verification                   | D6                       |
| 8   | Release management                            | D10, D7, D5, I2, I6      |
| 8.1 | System deployment                             | I2, D10                  |
| 8.2 | Preparation of user and administrator manuals | D5, D7                   |
| 9   | Documentation management                      | D3, D4, D5, D6, D7, D8, D10, D11 |
| 9.1 | Architecture and API documentation drafting   | D3, D4                   |
| 9.2 | Technical documentation and manuals drafting  | D5, D7, D10              |
| 9.3 | Security and licenses documentation drafting  | D8, D11                  |


---

# Gantt, dependencies, and critical path

## Activity table
| ID | Activity | Duration | Dependencies | Start | End | Critical | Milestone |
|:---|:---------|:---------|:-------------|:------|:----|:------|:---------|
| R# |          |          |              |       |     |       |          |


## Critical path
`X → X → X → ...`



---

# Risk Management

**Scales and thresholds**
- **Probability (P)**: 1 (rare) … 5 (almost certain)
- **Impact (I)**: 1 (minor) … 5 (critical)
- **Exposure**: `P × I` (range 1–25)

Risk level thresholds (by exposure):
- **Low**: 1–5
- **Medium**: 6–10
- **High**: 11–16
- **Very High**: >16



## Risks table
| ID | Risk | Category | P | I | P×I | Level | Mitigation / Response strategy |
|:---|:-----|:---------|--:|--:|----:|:------|:-------------------------------|
|  |      |          |   |   |     |       |                                |



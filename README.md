# NOVA Workshop

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Engineering reference

I’ve seen a green test run that discovered zero tests. NOVA Workshop collects engineering failures, the mechanisms behind them and a way to tell whether a repair actually works.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-NOVA-Workshop-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-NOVA-Workshop-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/nova-workshop.md)

## When is an old fix worth reusing?

The reviewed collection maps 227 mechanisms to 20 capabilities. Its 11 repair specifications are proposals. A mechanism earns its place in a new system only when the original failure can be reproduced there.

![Zero results give no evidence. Both tests can pass and still miss the deliberately broken sample.](docs/decision.svg)

In the public example, two passing cases still leave a question. Would those checks catch a deliberately broken implementation? The offline reviewer reads recorded results and the outcome of that control.

## The zero-test problem

A command can exit normally after discovering no tests. A summary built from the exit status alone can then report success. The proposed repair makes the discovered count, executed count, failure count and final verdict come from the same evaluation. The most informative test is an intentionally empty selection that must be refused.

The catalog also preserves supporting roles. One entry for external evidence import has 19 supporting mechanisms and zero primary assignments. Searching only the primary column would report an empty result even though all 19 records are present. The source review reconciled 227 unique mechanism identifiers across two tables into 20 capabilities.

<details>
<summary>Inspect the responsibilities</summary>

- **Search** · Locate the capability by primary and supporting assignments.
- **Review** · Read the conditions under which the mechanism was previously demonstrated.
- **Transfer** · Repeat the failure and its negative control in the target project before claiming success.

</details>

## The difference between a repair and a plan

Eleven repair specifications describe what an improved implementation should do. They are candidates. To give one credit in another project, reproduce the original failure on that target, apply the change and rerun the same case. A test record from a different installation is a useful lead.

## When both runtimes use the same name

One collection of 33 engineering notes covers a bridge between two runtimes. Both can expose packages under the same import name. In one Python process the result can depend on which package loaded first. The bridge runs the stages in separate processes, records what crossed the boundary and lets the originating side check the returned result. The lesson travels well to migration work where two versions of a library have to coexist.

## Challenge the repair

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

![Empty discovery — No evidence](art/first.svg)

Compare empty discovery with a partial run. Then change the negative control. Even a suite that reports every required case can miss a broken implementation.

![Partial suite — Audit coverage](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Empty discovery | No evidence |
| Partial suite | Audit coverage |
| Broken control | Weak test |
| Verified repair | Reproduced |
| Repeated name | Audit coverage |
| Test failed | Repair failed |

This example evaluates test records. A real transfer also needs an independent rerun on the target runtime.

Compare **Empty discovery** with **Broken control**. Only the second case contains both requested results, yet neither qualifies the repair.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "required": [
    "restore",
    "replay"
  ],
  "results": [],
  "exit_code": 0,
  "broken_rejected": true
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

</details>

---

Agent Builder gives a second view of why an exit code alone cannot settle an engineering question.

**Continue to [Agent Builder](https://github.com/Quant-Grade/QG-Agent-Builder)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)

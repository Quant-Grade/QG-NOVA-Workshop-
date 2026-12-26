# NOVA Workshop

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Reusable engineering intelligence

I have seen an all-green test run that discovered zero tests. The interesting part of a repair is proving that the original failure would still be caught.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-NOVA-Workshop-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-NOVA-Workshop-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/nova-workshop.md)

![Empty discovery — No evidence](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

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

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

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

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## A reusable answer to a recurring bug

NOVA Workshop is an engineering reference assembled from mechanisms found across earlier projects. It connects a failure someone can recognize with the code pattern, the conditions under which it was useful and a test that would expose an incomplete repair.

## The zero-test problem

A command can exit normally after discovering no tests. A summary built from the exit status alone can then report success. The proposed repair makes the discovered count, executed count, failure count and final verdict come from the same evaluation. The most informative test is an intentionally empty selection that must be refused.

The catalog also preserves supporting roles. One entry for external evidence import has 19 supporting mechanisms and zero primary assignments. Searching only the primary column would report an empty result even though all 19 records are present. The source review reconciled 227 unique mechanism identifiers across two tables into 20 capabilities.

| Component | What to check |
| --- | --- |
| **Search** | Locate the capability by primary and supporting assignments. |
| **Review** | Read the conditions under which the mechanism was previously demonstrated. |
| **Transfer** | Repeat the failure and its negative control in the target project before claiming success. |

## The difference between a repair and a plan

Eleven repair specifications describe what an improved implementation should do. They are candidates. To give one credit in another project, reproduce the original failure on that target, apply the change and rerun the same case. A test record from a different installation is a useful lead.

## When both runtimes use the same name

One collection of 33 engineering notes covers a bridge between two runtimes. Both can expose packages under the same import name. In one Python process the result can depend on which package loaded first. The bridge runs the stages in separate processes, records what crossed the boundary and lets the originating side check the returned result. The lesson travels well to migration work where two versions of a library have to coexist.

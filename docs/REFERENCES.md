# External research references

Consult these seven projects for prior observations and engineering practices. Each link points to the revision reviewed for this guide. OpenIMP2 builds and tests must run without checking out, downloading or executing any of these repositories. The [MIT license](../LICENSE) covers original OpenIMP2 contributions. See [rights and provenance](../NOTICE.md) for what stays private.

## Read these two first

### 1. [skaldic/imperialism2-hd](https://github.com/skaldic/imperialism2-hd/blob/5ba334e2595403ffe8c0f3fa548cc0d96369c56a/README.md#decompilation-tooling)

**Imperialism II · M1, issues #1–#4.** The authors report a January 1999 linker map and a June 1999 executable. Their estimate of roughly 93% describes how many game functions they could place using the map. It says nothing about the correctness of every proposed name or the percentage of matching code.

Check whether the local installation actually contains the same pair. Record the observed build identity, map provenance, coverage denominator and ambiguous cases. If the builds differ, keep the published estimate separate from the local result. Never seed the progress report with that percentage.

**Terms.** [PolyForm Noncommercial 1.0.0](https://github.com/skaldic/imperialism2-hd/blob/5ba334e2595403ffe8c0f3fa548cc0d96369c56a/LICENSE.md) covers the project's code and tools. Keep its scripts, tables, generated output, patch and assets outside OpenIMP2.

### 2. [agluszak/imperialism-decomp](https://github.com/agluszak/imperialism-decomp/blob/a46830297f984167c4e0bfb9633030b284476e19/README.md)

**Imperialism (1997) · M2–M6.** Read the [C++ reconstruction guide](https://github.com/agluszak/imperialism-decomp/blob/a46830297f984167c4e0bfb9633030b284476e19/decomp/README.md), [compiler and linker notes](https://github.com/agluszak/imperialism-decomp/blob/a46830297f984167c4e0bfb9633030b284476e19/decomp/docs/toolchain.md) and [compiler-generated code notes](https://github.com/agluszak/imperialism-decomp/blob/a46830297f984167c4e0bfb9633030b284476e19/decomp/docs/compiler-emissions.md). Look at how the project records tool versions, separates reviewed inputs from generated files and distinguishes authored functions from compiler helpers. Compare its function, data and regression checks with the checks planned for OpenIMP2.

This project studies the first game. Its compiler version, flags, layouts and addresses are specific to its target. Establish each corresponding fact for Imperialism II independently. Keep the Rust implementation separate from matching evidence.

**Terms.** No general reuse license was verified in the reviewed guides or standard license paths. Treat the material as reference only, including its configuration, headers, fixtures and analysis databases.

## Other references

| Project | Question to investigate | Terms observed at the linked revision |
| --- | --- | --- |
| [warthurton/imperialism-re](https://github.com/warthurton/imperialism-re/blob/e1d9fb8a5225ea3cdc1af4615459b9ecb9991dc9/README.md) | How does this first-game project mark uncertainty and separate local evidence from published notes? Review when defining the evidence schema in #5. | [MIT](https://github.com/warthurton/imperialism-re/blob/e1d9fb8a5225ea3cdc1af4615459b9ecb9991dc9/LICENSE). The README describes a noncommercial fan project. |
| [chriswilding/imp](https://github.com/chriswilding/imp/blob/ad2dad70f64d75021d6744820cf6e586dafa58620321ba1f2713565fe534b03c/README.md) | How do paired saves support a claim about a field? Compare the [format notes](https://github.com/chriswilding/imp/blob/ad2dad70f64d75021d6744820cf6e586dafa58620321ba1f2713565fe534b03c/examples/FORMAT.md) with local observations when studying serialization. | [Apache-2.0](https://github.com/chriswilding/imp/blob/ad2dad70f64d75021d6744820cf6e586dafa58620321ba1f2713565fe534b03c/LICENSE). |
| [ephbuck/Imperialism2_SGEditor](https://github.com/ephbuck/Imperialism2_SGEditor/blob/91368fb2aec9f7c0d9fa3b05a439555282deba58/README.md) | Which [tile](https://github.com/ephbuck/Imperialism2_SGEditor/blob/91368fb2aec9f7c0d9fa3b05a439555282deba58/TILE_STRUCTURE.md) and [province](https://github.com/ephbuck/Imperialism2_SGEditor/blob/91368fb2aec9f7c0d9fa3b05a439555282deba58/PROVINCE_STRUCTURE.md) fields are documented? Verify on-disk claims separately from in-memory layouts. | No general reuse license verified in the reviewed README or standard root license paths. |
| [ephbuck/Imperialism2_Patch](https://github.com/ephbuck/Imperialism2_Patch/blob/1b574c9332bf829dc4172252c9b0483c0c48eb99/README.md) | Could a local executable be patched? Consult the [binary hashes](https://github.com/ephbuck/Imperialism2_Patch/blob/1b574c9332bf829dc4172252c9b0483c0c48eb99/README.md#binary-hashes) and version notes in #1. Keep the selected installation untouched. | No general reuse license verified in the reviewed README or standard root license paths. |
| [treefairy/imp2dec](https://github.com/treefairy/imp2dec/blob/35be71fd4a4c3927c601b2a87dcd6badd2039f1e/README.md) | What is the scope of the PC resource archive tool? Distinguish resource decoding from executable analysis during inventory. | The [MIT license file](https://github.com/treefairy/imp2dec/blob/35be71fd4a4c3927c601b2a87dcd6badd2039f1e/LICENSE) and README noncommercial statement conflict. Do not assume permission to reuse the tool. |

## How to use the references

1. Read the priority pair first, then review the remaining five entries. Revisit the relevant documents as tasks arise. If offline, use these summaries, mark unread sources as pending and continue independent work.
2. In `.local/SESSION.md`, record the repository, revision, document, relevant claim, licensing observation and local result. Use **confirmed**, **contradicted**, **unverified** or **inapplicable**. Cite the revision actually read if it differs from this guide.
3. Write original tools and tests. Cite findings in your own words. Do not incorporate third-party code, translated implementations, tables, fixtures, binaries or assets. Do not add submodules or fetch steps. Keep the installation and private evidence local.
4. A source may suggest a hypothesis. Credit progress only for results reproduced on the pinned target under the [roadmap's criteria](PLAN.md). If a source is missing or disagrees with local evidence, record the discrepancy and continue.

# Finite follow-up and missed long-lived records in renewal processes

Research note v0.1, December 2, 2026. Jingkun Zhang, Independent Researcher, ORCID 0009-0002-5055-2527.

We quantify the unconditional false-negative probability of identifying an ongoing renewal interval as a top-k lifetime after finite additional observation, holding the completed comparison set fixed. An exact marked-renewal inclusion-exclusion formula holds for arbitrary iid positive integer lifetimes. For symmetric continuous random-walk records and horizon ratio h in [1/2,1], the limiting top-one miss probability is log((1+h)^2/(4h))/(2 pi), with uniform O(1/n) error when the ratio is at least one half. The near-full-horizon regime has an explicit discrete expansion. No external peer review, empirical climate validation or certified global priority is claimed.

Run `python verify.py` (standard library). main.pdf and main.tex contain the proof. Ties count in favor of the current interval; comparison set frozen at time n. Astra supplied the initial proof; ChatGPT independently reviewed it and added the limiting boundary argument. AI systems are not scholarly authors. Original text CC BY 4.0; original code MIT, to the extent of rights held.

## Published archive (2026-12-01)

- Version DOI: [10.5281/zenodo.24736608](https://doi.org/10.5281/zenodo.24736608)
- Concept DOI: 10.5281/zenodo.24736607
- [GitHub v0.1](https://github.com/kiritozjk/finite-follow-up-renewal-records/releases/tag/v0.1), immutable commit `e0d44ad70b3706a02f47c8d72a8dbf132998ae40`.
- Actual Zenodo ZIP: 150121 bytes; MD5 `85fd9baec905a73ca6c152f1eb8b514e`; SHA256 `4e12013b82997a34c35051781a437e2ed736cc618738f578bb3e7a446b6d12ff`; 12/12 exact tagged blob matches. No missing, extra or changed files.
- Post-release DOI entry only; tagged README and SHA256SUMS unchanged.

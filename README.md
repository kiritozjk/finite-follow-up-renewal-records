# Finite follow-up and missed long-lived records in renewal processes

Research note v0.1, December 2, 2026. Jingkun Zhang, Independent Researcher, ORCID 0009-0002-5055-2527.

We quantify the unconditional false-negative probability of identifying an ongoing renewal interval as a top-k lifetime after finite additional observation, holding the completed comparison set fixed. An exact marked-renewal inclusion-exclusion formula holds for arbitrary iid positive integer lifetimes. For symmetric continuous random-walk records and horizon ratio h in [1/2,1], the limiting top-one miss probability is log((1+h)^2/(4h))/(2 pi), with uniform O(1/n) error when the ratio is at least one half. The near-full-horizon regime has an explicit discrete expansion. No external peer review, empirical climate validation or certified global priority is claimed.

Run `python verify.py` (standard library). main.pdf and main.tex contain the proof. Ties count in favor of the current interval; comparison set frozen at time n. Astra supplied the initial proof; ChatGPT independently reviewed it and added the limiting boundary argument. AI systems are not scholarly authors. Original text CC BY 4.0; original code MIT, to the extent of rights held.

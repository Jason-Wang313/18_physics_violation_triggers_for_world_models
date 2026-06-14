# Reviewer Attacks

## Attack 1: This is just a verifier.
Response: The paper must emphasize that the check is action-conditioned and repair-localizing. A generic verifier says a transition is implausible; ACVT identifies the impossible causal conduit and the minimal outside-cone effect to repair.

## Attack 2: The toy physics is too simple.
Response: Agree partially. The claim is deliberately narrow: contact-boundary violations can be exposed with runnable evidence. The v3 paper is submission-ready only as a synthetic mechanism artifact, not as a real-robot safety result.

## Attack 3: Existing physics-informed or constrained models already do this.
Response: They usually bake constraints into prediction or check global physical laws. The novelty boundary is pre-execution action-effect support: can the proposed action physically cause each predicted change?

## Attack 4: Why not use uncertainty?
Response: The experiment should include cases where the smooth model is confidently interpolating near a contact threshold. ACVT is a structural residual, not an epistemic estimate.

## Attack 5: Contact cones need privileged geometry.
Response: This is a real limitation. The v3 cone-misspecification family quantifies it with wrong reach and separation parameters. Conservative smaller cones over-trigger but keep missed-invalid effects low; over-broad cones are harmful, with 1.25x reach missing 0.054 invalid effects. The all-cone negative control misses 0.776 invalid effects.

## Attack 7: Motion budget has better RMSE.
Response: Correct. The v3 paper reports motion-budget gain 0.764 versus ACVT gain 0.683. The defended claim is not universal scalar-RMSE dominance; it is that ACVT supplies an action-causal diagnostic and reason code for impossible predicted effects.

## Attack 8: Target-only projection games the metric.
Response: Correct. That is why target-only projection is included as a negative control. It can freeze non-target objects and look good in a near-miss toy metric, but it erases legitimate contact propagation and is not a valid manipulation monitor.

## Attack 6: Projection repair may hide model errors.
Response: The repair is intentionally conservative and local. The trigger also emits data-acquisition targets; projection is evidence that the residual contains actionable information, not a full learning algorithm.

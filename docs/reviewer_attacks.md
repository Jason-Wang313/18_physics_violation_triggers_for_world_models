# Reviewer Attacks

## Attack 1: This is just a verifier.
Response: The paper must emphasize that the check is action-conditioned and repair-localizing. A generic verifier says a transition is implausible; ACVT identifies the impossible causal conduit and the minimal outside-cone effect to repair.

## Attack 2: The toy physics is too simple.
Response: Agree partially. The claim is deliberately narrow: contact-boundary violations can be exposed with runnable evidence. The final judgment should be workshop/revise unless a stronger real-robot or 3D simulator study is added.

## Attack 3: Existing physics-informed or constrained models already do this.
Response: They usually bake constraints into prediction or check global physical laws. The novelty boundary is pre-execution action-effect support: can the proposed action physically cause each predicted change?

## Attack 4: Why not use uncertainty?
Response: The experiment should include cases where the smooth model is confidently interpolating near a contact threshold. ACVT is a structural residual, not an epistemic estimate.

## Attack 5: Contact cones need privileged geometry.
Response: This is a real limitation. The v2 stress test quantifies it by rerunning the trigger and repair with wrong reach and separation parameters. Conservative smaller cones over-trigger but still repair the toy errors; over-broad cones are harmful, dropping high-error F1 from 0.524 to 0.357 at 1.25x action reach.

## Attack 6: Projection repair may hide model errors.
Response: The repair is intentionally conservative and local. The trigger also emits data-acquisition targets; projection is evidence that the residual contains actionable information, not a full learning algorithm.

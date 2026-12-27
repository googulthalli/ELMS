# Skill Trigger Evaluation Guide

The trigger dataset contains positive and negative tasks for skill routing. Positive examples should activate the intended skill; negative examples should not activate it for unrelated requests.

Structural validation checks metadata/section shape and fixture coverage. It does not prove a model will route correctly. Behavioral evaluations must use an isolated synthetic repository, least privilege and no real credentials.

Record runtime/version, model/provider/gateway, prompt, expected/observed behavior, tools, output, evidence, pass/fail/unverified and limitations. Re-run when a skill or adapter changes.

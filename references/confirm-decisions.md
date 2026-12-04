# Record decisions from the conversation

The model operates the CLI. The researcher makes scientific decisions. Use the following workflow for protocol approval, screening, quality and extraction decisions, retrieval status, study linkage, study-link corrections, and optional unblinding.

1. Prepare a JSON payload with the fields listed below. Run {SLR} --project WORKSPACE prepare-confirmation ACTION PAYLOAD.
2. Show the researcher the exact action, decision details, rationale, supplied evidence, and relevant revision. For the protocol, show the protocol and workflow under review. Ask for explicit approval of this action. Record corrections in a new request. Silence, general task approval, and an agent proposal do not authorize a scientific decision.
3. After explicit approval, write a receipt with the untouched request and request_sha256 returned by the command, approved set to true, and response_reference set to a durable reference to the actual approval message when available. Use null when the runtime has no durable reference. Store receipts in the review workspace. Run {SLR} --project WORKSPACE record-confirmation RECEIPT. If the workspace head has changed, refresh the request and obtain approval for the current state.
4. Inspect the returned decision ID or action status. Continue from effective decisions. A deferred or unanswered request produces no recorded decision.

| Action | Required payload keys | Optional keys |
|---|---|---|
| approve-protocol | reviewer, reason | |
| review | reviewer, proposal_id | draft, adjudicate |
| retrieval | reviewer, report_id, status, reason | |
| link-study | reviewer, report_id, study_id, label | |
| unlink-study | reviewer, report_id, study_id, reason | |
| unblind | reviewer, reason | stage |

Set reviewer to a configured reviewer ID. For an independent review, collect the reviewer's own judgment in their own context before showing an agent recommendation or another judgment. Provide their decision as a complete draft object with the same target, stage, and revision as the proposal. Use adjudicate only when the researcher explicitly adjudicates existing judgments and the service permits it. Keep blinded review views in use until the protocol permits revealing recommendations. The unblind action returns a disclosed queue view for the approved request.

A receipt records approval relayed by the model. The local CLI can check payload integrity and current workspace state. It cannot authenticate the reviewer or establish that a chat response occurred. Enforce the human confirmation step in the agent workflow and use a trusted host when attribution must be authenticated. Existing interactive commands are available in human-operated environments.

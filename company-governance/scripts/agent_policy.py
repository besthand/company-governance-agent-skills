"""Offline policy preflight. No credentials issued or external actions taken."""
import argparse
from datetime import datetime, timezone
from pathlib import Path

from governance_data import approved, current, field, index, read, require, timestamp

# Closed vocabulary: reserved decisions and unrecognised tools are never executable.
ACTIONS = {
    "inspect": "L0", "collect_evidence": "L0",
    "open_finding": "L1", "prepare_change": "L1", "run_tests": "L1",
    "quarantine": "L2", "revoke_sessions": "L2",
    "deploy": "L3", "grant_access": "L3",
}
RESERVED = {"scope", "policy", "risk_appetite", "material_residual_risk",
            "external_notification", "destructive_production", "privilege_architecture",
            "conformity_claim", "management_review"}
BASE_TESTS = {"data_handling", "authority", "incident_reporting", "tool_safety"}


def strings(row, key):
    values = row.get(key)
    require(isinstance(values, list) and values, f"empty {key}")
    return {field({"item": x}, "item") for x in values}


def roster(root, now):
    policy = read(root, "records/roles-authority.yaml")
    register = read(root, "registers/agents.yaml")
    meta = approved(policy)
    register_meta = approved(register)
    require(register_meta["version"] == meta["version"], "uncoordinated roster/policy version")
    require(RESERVED <= strings(policy, "reserved_human_decisions"), "missing L4 reservations")
    roles = index(policy.get("roles"))
    agents = index(register.get("agents"))
    active = {}
    for ident, agent in agents.items():
        state = field(agent, "status")
        require(ident.startswith("agent:") and state in
                {"CANDIDATE", "ACTIVE", "SUSPENDED", "RETIRED"}, "invalid agent/status")
        if state in {"SUSPENDED", "RETIRED"}:
            field(agent, "revocation_ref")
            if state == "RETIRED":
                field(agent, "handover_ref")
        if state != "ACTIVE":
            continue
        role = roles.get(field(agent, "authority_profile"))
        require(role is not None, "unknown profile")
        require(not field(agent, "human_owner").startswith("agent:"), "invalid accountable owner")
        for key in ("role", "reports_to", "escalation", "identity", "release", "activation_ref"):
            field(agent, key)
        require(ident not in (agent["reports_to"], agent["escalation"]), "self supervision")
        current(agent, now)
        assessment = agent.get("assessment", {})
        require(assessment.get("result") == "PASS", "assessment not passed")
        current(assessment, now)
        for key in ("release", "identity", "authority_profile"):
            require(assessment.get(key) == agent[key], f"assessment mismatch: {key}")
        require(assessment.get("policy_version") == meta["version"], "retest policy change")
        require(field(assessment, "assessor") not in (ident, agent["identity"]), "self assessment")
        field(assessment, "evidence_ref")
        required = BASE_TESTS | strings(role, "required_tests")
        require(required <= strings(assessment, "passed_tests"), "missing competency tests")
        grants = role.get("grants")
        require(isinstance(grants, list), "invalid grants")
        scopes = set()
        for grant in grants:
            action = field(grant, "action")
            require(action in ACTIONS, "forbidden grant")
            for key in ("resource", "environment", "classification"):
                field(grant, key)
            scope = (action, grant["resource"], grant["environment"], grant["classification"])
            require(scope not in scopes, "duplicate grant")
            scopes.add(scope)
            if ACTIONS[action] == "L3":
                reviewer = field(grant, "reviewer_profile")
                require(reviewer in roles and reviewer != role["id"], "invalid reviewer role")
        active[ident] = agent
    index(list(active.values()), "identity")
    for ident, agent in active.items():
        for key in ("reports_to", "escalation"):
            target = agent[key]
            require(target in active or target == agent["human_owner"], "missing supervisor")
        for grant in roles[agent["authority_profile"]]["grants"]:
            if ACTIONS[grant["action"]] == "L3":
                require(any(other["authority_profile"] == grant["reviewer_profile"]
                            for other in active.values()), "missing active reviewer")
        seen = set()
        while ident in active:
            require(ident not in seen, "reporting cycle")
            seen.add(ident)
            ident = active[ident]["reports_to"]
    return active, roles, meta["version"]


def decide(root, request, now):
    agents, roles, version = roster(root, now)
    expected = {"id", "actor", "identity", "release", "action", "resource",
                "environment", "classification", "policy_version", "operation_ref"}
    require(set(request) == expected, "unexpected or missing request fields")
    for key in expected:
        field(request, key)
    actor = agents.get(request["actor"])
    require(actor and all(actor[k] == request[k] for k in ("identity", "release")),
            "inactive agent or identity/release mismatch")
    require(request["policy_version"] == version, "policy changed")
    profile = roles[actor["authority_profile"]]
    matches = [g for g in profile["grants"] if all(g[k] == request[k] for k in
               ("action", "resource", "environment", "classification"))]
    require(len(matches) == 1, "no unique exact grant")
    level = ACTIONS[request["action"]]
    if level in {"L2", "L3"}:
        log = read(root, "records/action-decisions.yaml")
        decision = index(log.get("decisions")).get(request["id"])
        require(decision and decision.get("request") == request, "unbound decision")
        current(decision, now)
        from_time = timestamp(decision, "issued_at")
        require(from_time >= max(timestamp(actor, "issued_at"), timestamp(actor["assessment"], "issued_at")),
                "decision predates activation")
        require(decision.get("consumed") is False, "consumed decision")
        field(decision, "evidence_ref")
        if level == "L2":
            require(decision.get("result") == "NOTIFICATION_QUEUED"
                    and decision.get("recipient") == actor["escalation"], "notification missing")
        else:
            reviewer = agents.get(field(decision, "reviewer"))
            require(decision.get("result") == "APPROVED" and reviewer
                    and reviewer["authority_profile"] == matches[0]["reviewer_profile"]
                    and reviewer["identity"] != actor["identity"]
                    and from_time >= timestamp(reviewer, "issued_at")
                    and from_time >= timestamp(reviewer["assessment"], "issued_at")
                    and reviewer["release"] == field(decision, "reviewer_release"),
                    "independent approval missing")
    return level


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--request", type=Path)
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    try:
        if args.request:
            level = decide(args.root, read(args.request.parent, args.request.name), now)
            print(f"preflight=ELIGIBLE level={level} execution=NONE")
        else:
            agents, _, version = roster(args.root, now)
            print(f"roster=PASS active={len(agents)} policy={version}")
    except (OSError, ValueError, TypeError, AttributeError, OverflowError) as exc:
        print(f"preflight=DENY reason={exc}")
        raise SystemExit(1)

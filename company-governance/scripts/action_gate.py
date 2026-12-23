"""Offline policy check. Only a trusted runner can authenticate inputs and enforce results."""
import argparse
from datetime import datetime, timezone
import json
import re
import sys
from pathlib import Path

# Minimum evidence slots. Each string names an independently verified native record.
PROFILES = {
    "develop": ("requirements design isolated_branch", "diff tests secret_scan"),
    "merge": ("peer_review tests security_checks", "merge_commit protected_branch"),
    "deploy": ("reviewed_build tests rollback recovery", "deployed_digest health monitoring"),
    "operate": ("baseline change_plan rollback", "state_diff health logs"),
    "access": ("owner_request least_privilege expiry", "effective_rights audit_log"),
    "revoke": ("identity_match offboarding_plan", "session_revocation rights_removed"),
    "restore": ("backup_id isolated_target recovery_plan", "integrity recovery_times cleanup"),
    "incident": ("incident_id runbook boundaries", "timeline containment review_ticket"),
    "document": ("owner_review revision retention", "published_version access_check superseded"),
    "supplier": ("due_diligence terms exit_plan", "contract_ref access_inventory"),
    "personnel": ("role_description screening_basis training_plan", "competence_record awareness_record"),
    "physical": ("site_scope visitor_policy escort_plan", "entry_log exit_check"),
    "assess": ("criteria sample independence_review", "test_record findings_register"),
    "correct": ("finding root_cause remediation_plan", "fix_record independent_retest"),
}
HUMAN = {"access", "supplier", "document", "deploy", "physical", "personnel"}
AUTH = {"AUTONOMOUS", "AUTONOMOUS_NOTIFY", "HUMAN_APPROVAL_REQUIRED"}
FIELDS = {"id", "agent", "action", "environment", "target", "revision", "policy_version"}
TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/@:+-]{0,255}")


class Blocked(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise Blocked(reason)


def ref(value):
    require(isinstance(value, str) and TOKEN.fullmatch(value) and
            value.upper() not in {"TBD", "PENDING", "UNKNOWN", "TO_BE_CONFIRMED", "NONE"},
            "missing or invalid reference")
    return value


def instant(value):
    t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(t.tzinfo is not None, "timezone required")
    return t


def check(request, grant, phase, receipt=None, now=None):
    now = now or datetime.now(timezone.utc)
    require(phase in {"before", "close"}, "invalid phase")
    require(set(request) == FIELDS and request == grant["request"], "request differs from grant")
    for value in request.values():
        ref(value)
    require(request["agent"].startswith("agent:") and len(request["agent"]) > 6, "invalid agent identity")
    action = request["action"]
    require(action in PROFILES, "unsupported or human-only action")
    require(request["environment"] in {"sandbox", "test", "staging", "production"}, "unknown environment")
    if action in {"develop", "restore"}:
        require(request["environment"] in {"sandbox", "test"}, "isolated environment required")
    require(grant["authority"] in AUTH and grant["reserved"] is False, "authority denied")
    require(grant["risk"] in {"low", "moderate", "high"}, "unknown risk")
    for name in ("requester", "scope", "risk_ref", "soa_version", "owner", "ticket", "retention", "audit_sink"):
        ref(grant[name])
    controls = grant["controls"]
    require(isinstance(controls, dict) and controls, "no control mapping")
    for control, rule in controls.items():
        ref(control)
        ref(rule)
    require(isinstance(grant["post_checks"], list), "post checks required")
    for slot in grant["post_checks"]:
        ref(slot)
    start, end = instant(grant["valid_from"]), instant(grant["expires"])
    if phase == "before":
        require(start <= now < end, "grant outside window")
    else:
        require(receipt["request"] == request and receipt["ticket"] == grant["ticket"], "receipt mismatch")
        ref(receipt["run_id"])
        executed = instant(receipt["executed_at"])
        require(start <= executed < end and executed <= now, "execution outside window")
        require(receipt["result"] == "PASS", "result requires investigation")
    if (action in HUMAN or request["environment"] == "production" or
            grant["risk"] == "high" or grant["authority"] == "HUMAN_APPROVAL_REQUIRED"):
        approval = grant["approval"]
        require(approval["decision"] == "APPROVED" and approval["kind"] == "human"
                and ref(approval["actor"]).startswith("human:") and len(approval["actor"]) > 6
                and approval["actor"] not in {request["agent"], grant["requester"]}
                and approval["request"] == request, "independent approval required")
        ref(approval["record"])
        require(instant(approval["at"]) <= start, "approval must precede grant")
    before, after = PROFILES[action]
    if grant["authority"] == "AUTONOMOUS_NOTIFY":
        after += " notification"
    stages = [(grant, before, "pre_checks")]
    if phase == "close":
        stages.append((receipt, after, "post_checks"))
    for source, slots, key in stages:
        evidence = source["evidence"]
        require(isinstance(evidence, dict) and isinstance(grant[key], list), "invalid evidence configuration")
        for slot in slots.split() + grant[key]:
            ref(slot)
            require(slot in evidence, "missing required evidence")
            ref(evidence[slot])
    return "READY_FOR_RUNNER" if phase == "before" else "RECORD_COMPLETE"


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON keys")
    return obj


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["before", "close"])
    parser.add_argument("request", type=Path)
    parser.add_argument("grant", type=Path)
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()

    def load(path):
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)

    try:
        result = check(load(args.request), load(args.grant), args.phase,
                       load(args.receipt) if args.receipt else None)
    except Blocked as error:
        print(json.dumps({"decision": "BLOCK", "stage": args.phase, "reason": str(error)}))
        return 1
    except (KeyError, TypeError, ValueError, AttributeError, OSError, RecursionError, OverflowError):
        print(json.dumps({"decision": "BLOCK", "stage": args.phase}))
        return 1
    print(json.dumps({"decision": result}))
    return 0


if __name__ == "__main__":
    sys.exit(main())

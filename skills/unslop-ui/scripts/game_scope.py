"""Plan a game or asset review, then validate the evidence with check_actions."""
import argparse
import json
from pathlib import Path
import re
import sys

from check_actions import GROUPS, check, filled, unique_keys

ROOT = Path(__file__).resolve().parents[1]
OWNERS = {
    "face": "face_identity",
    "npc": "npc_route death",
    "objects": "object_use handoff tape",
    "forest": "canopy tree_climb sticks",
    "lake": "lake_surface swim_motion jet_ski rowing hull_motion",
    "spray": "spray spray_reaction spray_surface",
    "acting": "motion_plan body_acting",
    "typography": "type_review",
    "inventory": "menu_flow item_ui icon_review",
    "optimization": "frame_budget runtime_resources",
    "audio": "audio dialogue soundscape",
    "likeness": "sheet_intake turnaround reference_match meshy",
    "cutscenes": "mature_scene cutscene scene_skip scene_choices scene_checkpoint scene_network",
    "weapons": "weapon melee ranged charged throwable mounted",
    "garage": "garage turbo ecu electric_drive",
    "vehicles": "driving rider tracked trailer watercraft fixed_wing rotor rail",
    "tools": "tool shovel repair harvest",
    "lighting": "lighting sun flashlight campfire laser",
    "surfaces": "glass fracture dirt",
    "wildlife": "animal_acting animal_encounter wildlife tracking reptile snake bird_flight aquatic amphibian_jump multilegged",
    "settings": "settings display captions",
    "performance": "face emotion crying laughter",
    "devices": "phone power",
    "world": "breath_fx weather temperature water ice snow trees",
    "damage": "damage blood",
    "verification": "motion_review limb_review",
    "movement": "walk_review paired_walk movement impact jump ragdoll animation sprint",
    "brawl": "shove punch group_fight mma fight_style",
    "pole": "pole_contact pole_spin pole_costume",
    "characters": "hands skeleton soft_tissue carry",
    "dance": "dance dance_floor dance_partner dance_group",
    "wardrobe": "gear clothing cloth_motion closures",
}
# Guide names and suggested action groups. Combine profiles for hybrid projects.
DANCE_GUIDES = "dance performance characters movement wardrobe gameplay verification"
DANCE_GROUPS = "movement animation skeleton soft_tissue dance emotion clothing cloth_motion motion_review"
PROFILES = {
    "layered_motion": ("movement characters gameplay verification render optimization", "movement animation hands skeleton motion_review frame_budget runtime_resources"),
    "layered_scene": ("assets lighting realism render optimization gameplay verification", "lighting frame_budget runtime_resources"),
    "threejs": ("assets realism lighting render optimization verification", "lighting frame_budget runtime_resources"),
    "face_identity": ("face performance characters movement acting gameplay verification", "face_identity face animation skeleton motion_review"),
    "npc": ("npc movement characters acting gameplay verification", "npc_route movement animation skeleton motion_review"),
    "death": ("npc damage movement characters acting gameplay verification", "death impact animation skeleton motion_review"),
    "objects": ("objects gameplay verification acting", "object_use motion_plan"),
    "handoff": ("npc objects inventory characters movement acting gameplay verification", "npc_route object_use handoff movement animation hands carry skeleton motion_review"),
    "tape": ("objects tools characters movement acting gameplay verification", "object_use tape tool hands carry animation skeleton motion_review"),
    "forest": ("forest world assets render gameplay verification", "trees canopy"),
    "tree_climb": ("forest world characters movement gameplay verification", "trees canopy tree_climb movement animation hands skeleton motion_review"),
    "sticks": ("forest world assets characters movement gameplay verification", "sticks hands carry animation skeleton motion_review"),
    "lake": ("lake world render gameplay verification", "lake_surface"),
    "swim": ("lake world characters movement gameplay verification", "lake_surface water swim_motion movement animation hands skeleton motion_review"),
    "watercraft": ("lake world vehicles gameplay verification", "lake_surface watercraft hull_motion"),
    "jet_ski": ("lake world vehicles characters movement gameplay verification", "lake_surface watercraft hull_motion jet_ski rider hands animation skeleton motion_review"),
    "rowboat": ("lake world vehicles characters movement gameplay verification", "lake_surface watercraft hull_motion rowing hands animation skeleton motion_review"),
    "spray": ("spray tools characters movement gameplay verification world render audio", "spray tool carry hands skeleton movement animation motion_review"),
    "spray_reaction": ("spray performance characters movement gameplay verification audio", "spray_reaction face emotion skeleton animation motion_review"),
    "spray_surface": ("spray world surfaces render gameplay verification", "spray_surface"),
    "animal": ("wildlife acting gameplay verification", "animal_acting animal_encounter motion_plan"),
    "fight_style": ("brawl characters movement gameplay verification damage", "fight_style movement animation hands skeleton impact motion_review"),
    "acting": ("acting characters movement performance gameplay verification", "body_acting motion_plan animation skeleton motion_review"),
    "typography": ("typography play voice verification", "type_review"),
    "mma": ("brawl characters movement damage gameplay verification performance", "mma punch movement animation hands skeleton damage impact ragdoll emotion motion_review"),
    "lighting": ("lighting render gameplay verification", "lighting"),
    "laser": ("lighting gameplay render verification", "laser lighting"),
    "inventory": ("inventory play voice settings gameplay verification", "menu_flow item_ui icon_review"),
    "icons": ("inventory play assets verification", "icon_review"),
    "walk": ("movement characters gameplay verification", "movement animation hands skeleton motion_review"),
    "paired_walk": ("movement characters gameplay verification", "movement animation hands skeleton paired_walk motion_review"),
    "optimize": ("optimization gameplay verification", "frame_budget runtime_resources"),
    "breath": ("world performance gameplay verification render", "breath_fx"),
    "audio": ("audio settings gameplay verification", "audio"),
    "dialogue": ("audio voice performance settings gameplay verification", "audio dialogue"),
    "soundscape": ("audio settings world gameplay verification", "audio soundscape"),
    "turnaround": ("likeness assets characters", "sheet_intake turnaround"),
    "sheet": ("likeness characters movement performance wardrobe assets gameplay verification realism lighting render",
              "sheet_intake turnaround reference_match meshy skeleton soft_tissue hands face clothing cloth_motion movement impact jump ragdoll motion_review"),
    "cinematic": ("cutscenes gameplay play voice realism lighting render settings performance",
                  "cutscene scene_skip emotion"),
    "game": ("inventory play voice assets gameplay settings render verification audio optimization", "settings audio frame_budget runtime_resources menu_flow icon_review"),
    "asset": ("assets realism lighting render verification", "lighting"),
    "ui": ("inventory play voice verification", "menu_flow icon_review"),
    "cloth": ("wardrobe characters movement gameplay verification render",
              "clothing cloth_motion closures skeleton movement animation motion_review"),
    "carry": ("characters movement gameplay verification devices", "movement animation hands skeleton carry motion_review"),
    "sprint": ("characters movement gameplay verification", "movement animation sprint skeleton motion_review"),
    "brawl": ("brawl characters movement damage gameplay verification performance",
              "shove punch group_fight movement animation hands skeleton damage impact ragdoll emotion motion_review"),
    "mature": ("cutscenes voice settings gameplay verification", "mature_scene"),
    "character": ("characters movement performance wardrobe assets gameplay verification",
                  "movement animation hands skeleton soft_tissue emotion clothing cloth_motion impact jump ragdoll motion_review"),
    "pole": (DANCE_GUIDES + " pole realism", DANCE_GROUPS + " pole_contact pole_spin hands"),
    "dance": (DANCE_GUIDES, DANCE_GROUPS),
    "duet": (DANCE_GUIDES, DANCE_GROUPS + " hands dance_partner"),
    "crew": (DANCE_GUIDES, DANCE_GROUPS + " dance_group"),
    "fps": ("weapons characters movement damage gameplay assets realism lighting render",
            "weapon ranged hands skeleton movement animation impact ragdoll damage motion_review"),
    "emotion": ("performance characters movement gameplay verification realism",
                "emotion crying laughter skeleton motion_review"),
    "closeup": ("performance characters assets realism lighting render",
                "face emotion skeleton motion_review"),
    "environment": ("world surfaces assets realism lighting render gameplay", "lighting"),
    "racing": ("vehicles surfaces lighting world gameplay characters movement realism render",
               "driving lighting motion_review"),
    "survival": ("world tools wardrobe damage wildlife devices lighting gameplay",
                 "weather trees tool gear damage lighting"),
    "combat": ("weapons damage movement gameplay", "weapon damage impact"),
    "hunting": ("wildlife world lighting gameplay", "wildlife tracking trees lighting"),
    "sim": ("devices world gameplay verification", ""),
    "adventure": ("world gameplay movement lighting", "movement lighting"),
    "strategy": ("play voice gameplay verification", ""),
    "puzzle": ("play voice verification", ""),
    "horror": ("fear gameplay experience", ""),
    "rigpass": ("rigpass production performance characters movement", "face emotion skeleton motion_review"),
    "blender": ("production assets render", ""),
    "reference": ("evidence", ""),
    "connected": ("launch", ""),
    "creative": ("creative-scope", ""),
    "custom": ("", ""),
}
BASE = {"direction", "review", "verification"}


def catalog():
    linked = set(re.findall(r"\(references/([\w-]+)\.md\)", (ROOT / "SKILL.md").read_text(encoding="utf-8")))
    guides = {p.stem for p in (ROOT / "references").glob("*.md")}
    if linked != guides or not BASE.union(OWNERS) <= guides:
        raise ValueError("missing or unlinked skill guides: " + str((linked ^ guides) | (BASE.union(OWNERS) - guides)))
    groups = [g for names in OWNERS.values() for g in names.split()]
    if set(groups) != set(GROUPS) or len(groups) != len(GROUPS):
        raise ValueError("update OWNERS for every new or duplicated action group")
    return sorted(guides)


def template(profiles):
    guides = catalog()
    use, groups = BASE.copy(), set()
    for name in profiles:
        a, b = PROFILES[name]
        use.update(a.split())
        groups.update(b.split())
    if "game" in profiles or groups.intersection({"carry", "tool", "weapon", "item_ui"}):
        use.add("objects")
        groups.add("object_use")
    if "game" in profiles:
        use.add("npc")
    if "trees" in groups:
        use.add("forest")
        groups.add("canopy")
    if groups.intersection({"water", "watercraft", "aquatic"}):
        use.add("lake")
        groups.add("lake_surface")
    if "wildlife" in use:
        use.update({"acting", "verification", "characters"})
        groups.update({"animal_acting", "motion_plan", "limb_review"})
    if groups.intersection({"mma", "punch", "group_fight"}):
        groups.add("fight_style")
    if "game" in profiles:
        use.add("lighting")
    if "lighting" in use:
        groups.add("lighting")
    if set(profiles).intersection({"game", "ui", "inventory", "cinematic"}) or "captions" in groups:
        use.add("typography")
        groups.add("type_review")
    if "game" in profiles or groups.intersection({"movement", "animation", "face", "emotion", "cutscene", "weapon", "driving", "tool"}):
        use.add("acting")
        groups.add("motion_plan")
    if groups.intersection({"movement", "animation", "face", "emotion"}):
        use.add("acting")
        groups.add("body_acting")
    if groups.intersection({"face", "body_acting", "cutscene", "animal_acting", "reference_match", "dialogue", "emotion", "movement", "animation"}):
        use.add("face")
        groups.add("face_identity")
    if "movement" in groups:
        groups.add("walk_review")
    if groups.intersection({"skeleton", "movement", "hands", "cutscene", "driving", "tool", "weapon", "rider"}):
        use.add("characters")
        groups.add("limb_review")
    # Review guides add evidence to the plan without inventing new game actions.
    if "game" in profiles or "gameplay" in use:
        use.add("fieldchecks")
    if use.intersection({"play", "inventory", "lighting", "render", "damage"}):
        use.add("experience")
    if "motion_plan" in groups or "cloth_motion" in groups:
        use.add("kinetics")
    if set(profiles).intersection({"creative", "mature", "horror", "reference", "dialogue", "cinematic"}):
        use.add("creative-scope")
    if not use <= set(guides) or not groups <= set(GROUPS):
        raise ValueError("unknown profile entry")
    return {
        "profiles": profiles, "brief": "", "assumptions": "",
        "guides": {g: "use" if g in use else "" for g in guides},
        "groups": {k: "use" if k in groups else "" for k in GROUPS},
        "omit_actions": {}, "extra": [],
    }


def decision(value, label):
    if value == "use":
        return True
    if isinstance(value, str) and value.startswith("skip:") and filled(value[5:]):
        return False
    raise ValueError(f"{label}: choose use or skip: specific reason")


def requirements(plan):
    if not isinstance(plan, dict):
        raise ValueError("expected a plan object")
    profiles = plan.get("profiles")
    if not isinstance(profiles, list) or not profiles or not all(
        isinstance(n, str) and n in PROFILES for n in profiles
    ):
        raise ValueError("missing or unknown profiles")
    expected = template(profiles)
    if set(plan) != set(expected):
        raise ValueError("plan fields changed, reconcile against a fresh template")
    for key in ("brief", "assumptions"):
        if not filled(plan[key]):
            raise ValueError(f"describe {key}")
    for key in ("guides", "groups"):
        if not isinstance(plan[key], dict) or set(plan[key]) != set(expected[key]):
            raise ValueError(f"{key} list changed, reconcile against a fresh template")
    use = {g for g, v in plan["guides"].items() if decision(v, g)}
    if not BASE <= use or use == BASE:
        raise ValueError("include direction, review, verification and a relevant production guide")
    required = {"guide_" + g for g in use}
    if {"layered_motion", "layered_scene"}.intersection(profiles):
        required.update({"layer_comparisons", "gameplay_parity", "combined_frame_capture"})
    required.update({"requirement_coverage", "related_regression_replay"})
    if "game" in profiles:
        required.update({"game_bible", "prototype_decision"})
    selected = {k for k, v in plan["groups"].items() if v == "use"}
    if "face_identity" in selected or "face" in selected:
        required.update({"approved_reference_comparison", "continuous_face_review"})
    if selected.intersection({"hands", "handoff", "carry"}) or "fps" in profiles:
        required.update({"shoulder_wrist_reach", "keyed_finger_contact_release"})
    if "soft_tissue" in selected:
        required.update({"gravity_support_review", "deformation_stability_budget"})
    actions = set()
    omitted = plan["omit_actions"]
    if not isinstance(omitted, dict) or not all(map(filled, omitted.values())):
        raise ValueError("give each omitted action a reason")
    for owner, names in OWNERS.items():
        for name in names.split():
            choice = plan["groups"][name]
            if owner not in use and choice == "":
                continue  # The guide's stated exclusion applies to all its groups.
            if decision(choice, name):
                if owner not in use:
                    raise ValueError(f"{name} needs guide {owner}")
                group = set(GROUPS[name].split())
                if group <= omitted.keys():
                    raise ValueError(f"explicitly skip empty group {name}")
                actions.update(group)
    if not omitted.keys() <= actions:
        raise ValueError("omit_actions must reference selected actions")
    extra = plan["extra"]
    if not isinstance(extra, list) or not all(map(filled, extra)) or not extra:
        raise ValueError("include at least one project-specific acceptance test in extra")
    if len(set(extra)) != len(extra) or set(extra) & (required | actions):
        raise ValueError("use distinct project-specific test names")
    return sorted(required | (actions - omitted.keys()) | set(extra))


def scaffold(names):
    return {"groups": [], "extra": names, "actions": {
        name: dict(event="", driver="", contact="", exit="", test="",
                   assets=[], evidence=[], status="pending") for name in names
    }}


def verify(plan, record, root):
    names = requirements(plan)
    if not isinstance(record, dict) or record.get("extra") != names or record.get("groups") != []:
        raise ValueError("record differs from the plan, merge against a fresh scaffold")
    return check(record, root)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def route_stage(data):
    """Route current observations supplied by the agent. Never infer user consent."""
    tasks = {"build", "continue", "review", "repair", "asset", "ui", "animation",
             "audio", "tune", "mechanic", "test", "release", "layout", "art"}
    signals = {"new", "brief", "blockout", "playable", "slice", "production",
               "polish", "release", "shipped"}
    decisions = {"unknown", "asked", "chosen", "approved", "skip", "revise"}
    if not isinstance(data, dict) or set(data) != {"scope", "task", "decision", "evidence"}:
        raise ValueError("provide scope, task, decision and evidence")
    scope, task, choice, seen = (data[k] for k in ("scope", "task", "decision", "evidence"))
    if not all(isinstance(v, str) and v.strip() for v in (scope, task, choice)):
        raise ValueError("expected nonempty scope, task and decision strings")
    if task not in tasks or choice not in decisions:
        raise ValueError("unknown task or greybox decision")
    if (not isinstance(seen, dict) or not seen.keys() <= signals
            or not all(isinstance(v, str) and v.strip() for v in seen.values())):
        raise ValueError("use supported signals with observed source descriptions")
    stage = next((s for s in ("shipped", "release", "polish", "production", "slice",
                              "blockout", "playable", "brief", "new") if s in seen), "unknown")
    def result(action):
        return dict(scope=scope, stage=stage, task=task, decision=choice, action=action,
                    evidence=seen)
    if task in {"review", "test"}:
        return result("inspect_only")
    if task in {"repair", "ui", "asset", "audio", "animation", "tune", "mechanic"}:
        return result("focused_change")
    if task == "release":
        return result("verify_release_readiness")
    if "new" in seen and set(seen) - {"new", "brief"}:
        return result("reconcile_scope")
    if choice == "revise":
        return result("iterate_layout")
    if choice == "chosen":
        if task == "art":
            return result("hold_art_for_layout_review")
        return result("iterate_layout" if "blockout" in seen else "build_playable_prototype")
    if task == "layout":
        return result("iterate_layout" if "blockout" in seen else "work_on_layout")
    if choice == "asked":
        return result("await_existing_choice")
    if stage in {"release", "shipped"}:
        return result("preserve_release_baseline")
    if stage in {"polish", "production", "slice"}:
        return result("continue_" + stage)
    if choice in {"skip", "approved"}:
        return result("style_sample_then_integrate")
    if stage == "blockout":
        return result("hold_art_for_layout_review" if task == "art" else "playtest_layout")
    if stage == "playable":
        return result("validate_loop_then_slice")
    if stage in {"new", "brief"}:
        return result("offer_prototype_once")
    return result("inspect_target")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    commands.add_parser("stage").add_argument("observations", type=Path)
    init = commands.add_parser("init")
    init.add_argument("profiles", nargs="+", choices=sorted(PROFILES))
    for command in ("scaffold", "check"):
        sub = commands.add_parser(command)
        sub.add_argument("plan", type=Path)
        if command == "check":
            sub.add_argument("record", type=Path)
    try:
        args = parser.parse_args()
        if args.command == "stage":
            print(json.dumps(route_stage(read(args.observations)), indent=2))
        elif args.command == "list":
            for guide in catalog():
                print(guide, "->", OWNERS.get(guide, "guide review only"))
                for group in OWNERS.get(guide, "").split():
                    print("  ", group, "->", GROUPS[group])
        elif args.command == "init":
            print(json.dumps(template(args.profiles), indent=2))
        elif args.command == "scaffold":
            print(json.dumps(scaffold(requirements(read(args.plan))), indent=2))
        else:
            errors = verify(read(args.plan), read(args.record), args.record.resolve().parent)
            if errors:
                print(*errors, sep="\n", file=sys.stderr)
                return 1
            print("Declared coverage complete. Inspect evidence and exclusions before approval.")
        return 0
    except (ValueError, OSError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

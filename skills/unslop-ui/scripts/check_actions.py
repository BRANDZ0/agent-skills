"""Check declared action coverage and local supporting files. Python 3.9+."""
import argparse
import json
from pathlib import Path
import sys

GROUPS = {
    "face_identity": "identify_master_head verify_head_binding compare_neutral_face isolate_expression_layers check_face_drift verify_face_return inspect_runtime_face",
    "npc_route": "npc_plan npc_clearance npc_turn npc_yield npc_replan npc_unreachable npc_arrive npc_resume",
    "death": "death_commit death_stop_tasks death_release_props death_pose_transfer death_settle death_persist death_replay",
    "object_use": "object_origin object_affordance object_change object_cancel object_persist",
    "handoff": "gift_reserve gift_retrieve gift_offer gift_accept gift_stow gift_full gift_interrupt gift_replay",
    "tape": "tape_find_end tape_unwind tape_anchor tape_conform tape_tear tape_remaining tape_restore",
    "canopy": "tree_seed_variants branch_join branch_bend leaf_attach leaf_wind canopy_lod",
    "tree_climb": "climb_approach climb_reach climb_transfer climb_fork climb_rest climb_descend climb_release climb_support_loss",
    "sticks": "stick_detach stick_pickup stick_carry stick_drop stick_persist",
    "lake_surface": "lake_depth lake_shore lake_wave_sync lake_reflection lake_ripple lake_submerge",
    "swim_motion": "swim_entry swim_stroke tread_water swim_turn_body swim_resurface swim_exit",
    "hull_motion": "hull_trim hull_load hull_drift hull_wake hull_ground hull_board",
    "jet_ski": "jet_start jet_intake jet_turn jet_coast jet_reentry jet_remount",
    "rowing": "oar_bind oar_catch oar_drive oar_extract oar_recover oar_asymmetry oar_blocked",
    "spray": "spray_start spray_track spray_blocker spray_empty spray_cancel spray_cleanup",
    "spray_reaction": "exposure_miss exposure_guard exposure_expression exposure_interrupt exposure_recover",
    "spray_surface": "spray_deposit spray_runoff spray_material spray_persistence",
    "animal_acting": "species_pose species_attention species_expression species_settle",
    "animal_encounter": "animal_warn animal_avoid animal_commit animal_miss animal_disengage",
    "fight_style": "verify_style_stance verify_style_footwork verify_style_transition verify_style_recovery",
    "motion_plan": "inventory_motion_triggers review_missing_transitions verify_motion_interruptions",
    "body_acting": "review_rest_pose check_weight_transfer inspect_attention test_talk_listen inspect_frozen_channels verify_acting_recovery",
    "type_review": "assign_type_roles compare_font_samples check_glyph_coverage verify_text_scale inspect_hud_digits inspect_localized_layout",
    "mma": "fight_stance fight_range fight_evade fight_kick fight_clinch fight_takedown fight_ground fight_break fight_stoppage fight_reset",
    "laser": "beam_source beam_obstruction beam_surface beam_endpoint beam_stop beam_replay",
    "menu_flow": "menu_entry_focus menu_navigate menu_back_restore menu_input_switch menu_interrupt menu_safe_area",
    "item_ui": "pack_open pack_move pack_split pack_merge pack_full pack_cancel pack_sort hotbar_assign hotbar_equip hotbar_deplete pack_save_restore pack_reconcile",
    "icon_review": "icon_family_compare icon_small_size icon_state_contrast icon_binding_fallback",
    "walk_review": "walk_start_stop walk_steady_stride walk_turn_reverse walk_foot_lock walk_arm_balance walk_surface_change walk_frame_review",
    "paired_walk": "pair_approach pair_grasp pair_stride pair_corner pair_reach_limit pair_release pair_interrupt",
    "frame_budget": "define_target_device capture_frame_baseline isolate_runtime_bottleneck compare_frame_pacing verify_gameplay_parity",
    "runtime_resources": "profile_cold_load check_streaming_hitches compare_memory_snapshots stress_runtime_peak verify_sustained_play",
    "breath_fx": "align_exhale verify_inhale_gap compare_warm_cold test_breath_wind check_mouth_cover verify_droplet_trigger interrupt_breath inspect_breath_camera",
    "audio": "define_sound_identity compare_audio_takes inspect_audio_export audition_game_mix verify_audio_trigger",
    "dialogue": "infer_voice_cues map_model_controls separate_voice_tracks check_cue_leakage lock_voice_identity verify_spoken_words check_line_delivery sync_dialogue_captions test_line_interrupt",
    "soundscape": "verify_sound_variation listen_loop_boundary test_audio_distance check_audio_transition stress_voice_budget",
    "sheet_intake": "review_supplied_views record_height_and_age resolve_missing_views",
    "turnaround": "face_front face_left face_right body_front body_left body_right body_back generate_sheet review_sheet_likeness verify_face_across_poses",
    "reference_match": "inspect_sheet compare_silhouette compare_face refine_geometry verify_export_likeness",
    "meshy": "record_owner_permission verify_meshy_connection confirm_transfer_scope track_model_task inspect_meshy_result blender_import",
    "soft_tissue": "fit_tissue_weights test_breast_motion test_glute_motion test_contact_compression verify_tissue_settle verify_outfit_clearance compare_tissue_reference test_asymmetric_loading verify_release_trace",
    "pole_contact": "pole_align pole_grip_transfer pole_climb pole_leg_lift pole_leg_lower pole_leg_hold pole_invert pole_slide pole_floor_return pole_cancel pole_clearance",
    "pole_spin": "pole_orbit pole_rotating_anchor pole_spin_decay pole_release_velocity",
    "pole_costume": "stage_item_grip stage_item_detach stage_item_release stage_item_reset",
    "dance": "dance_entry dance_foot_plant dance_loop_seam dance_cancel dance_recovery dance_style_reference dance_weight_transfer dance_accent_timing dance_phrase_variation dance_tempo_review dance_contact_path dance_balance_transfer dance_takeoff_landing dance_spin_control",
    "dance_floor": "dance_support_switch dance_floor_clearance dance_freeze_exit",
    "dance_partner": "dance_pair_spacing dance_join dance_turn_lead dance_hand_release dance_pair_interrupt",
    "dance_group": "dance_formation dance_lane_crossing dance_stagger dance_resync dance_member_exit",
    "skeleton": "map_bones verify_bind verify_weights test_joint_limits reimport_rig",
    "jump": "jump_windup takeoff air_pose land recover_landing",
    "ragdoll": "fit_physics_bodies limit_joints handoff_velocity ragdoll_contact settle_ragdoll recover_control",
    "cutscene": "scene_trigger scene_bind scene_camera scene_sync scene_pause scene_interrupt scene_return",
    "scene_skip": "skip_entry skip_at_commit skip_exit compare_scene_outcomes",
    "scene_choices": "scene_choice_focus scene_branch_commit skip_to_choice",
    "scene_checkpoint": "save_scene load_scene replay_scene",
    "scene_network": "scene_join scene_vote scene_disconnect scene_authority",
    "weapon": "equip_weapon ready_weapon use_weapon cancel_use stow_weapon",
    "melee": "swing_contact swing_miss block_reaction interrupt_swing",
    "ranged": "aim blocked_aim fire empty_use reload interrupt_reload",
    "charged": "start_charge cancel_charge release_charge",
    "throwable": "throw_release interrupt_throw resolve_throw",
    "mounted": "mount_control mounted_use dismount_control",
    "garage": "preview_part reject_part install_part remove_part restore_stock reload_build",
    "turbo": "boost_rise boost_decay throttle_reapply",
    "ecu": "select_map reject_map reload_map",
    "electric_drive": "drive_power regen charge_limit",
    "rider": "mount_rider lean_turn rider_stop dismount_rider",
    "tracked": "track_contact pivot_turn track_stop",
    "trailer": "couple reverse_trailer uncouple",
    "watercraft": "float_hull steer_hull dock",
    "fixed_wing": "takeoff bank stall_response land_aircraft",
    "rotor": "hover rotor_clearance hover_land",
    "rail": "rail_curve rail_switch rail_stop",
    "tool": "tool_grip tool_contact tool_miss cancel_tool",
    "shovel": "dig load_blade carry_soil dump_soil blocked_dig reload_edit",
    "repair": "begin_repair pause_repair finish_repair",
    "harvest": "harvest_contact deplete_target collect_yield",
    "lighting": "source_alignment check_occlusion exposure_transition",
    "sun": "sunrise midday sunset midnight",
    "flashlight": "toggle_beam beam_contact drain_cell stow_light",
    "campfire": "ignite refuel embers extinguish",
    "glass": "pane_reflection pane_visibility pane_collision",
    "fracture": "crack_pane break_pane repeat_impact reload_pane",
    "dirt": "soil_contact accumulate_grime dry_mud clean_patch",
    "reptile": "reptile_turn body_clearance rest_pose",
    "snake": "slither coil tail_follow",
    "bird_flight": "launch glide perch fold_wings",
    "aquatic": "swim_turn avoid_bank water_route",
    "amphibian_jump": "compress leap forelimb_land",
    "multilegged": "leg_sequence planted_support obstacle_step",
    "settings": "open_settings change_graphics change_audio rebind apply_settings discard_settings reset_settings reload_settings",
    "display": "preview_mode confirm_mode timeout_revert",
    "captions": "enable_captions muted_dialogue sound_cue overlap_cues cancel_cue",
    "emotion": "acting_trigger acting_gaze acting_breath acting_face_body_sync acting_interrupt acting_recover",
    "crying": "cry_onset sob_pause tear_continuity cry_recovery",
    "laughter": "laugh_onset laugh_pulses laugh_inhale laugh_recovery",
    "face": "speech lip_seal blink gaze talk_walk interrupt_speech",
    "phone": "draw_phone tap_screen answer_call stow_phone interrupt_phone dead_phone",
    "power": "switch_load disconnect overload restore_power reload_power",
    "weather": "change_weather shelter wetness dry_out",
    "temperature": "cold_exposure heat_exposure thermal_recovery",
    "water": "wade swim float leave_water",
    "ice": "ice_brake ice_turn regain_grip",
    "snow": "snow_step compact_snow age_tracks",
    "trees": "root_fit wind_sway tree_collision tree_lod",
    "damage": "safe_land hard_land moving_land repeated_hit health_recovery",
    "blood": "hit_effect suppress_blood clean_effects",
    "wildlife": "graze detect flee regroup resume_activity",
    "tracking": "leave_track age_track investigate_track",
    "motion_review": "deformation_check contact_check transition_check export_check",
    "movement": "idle walk run stop turn crouch crouch_move rise",
    "impact": "flinch brace stagger fall_back fall_front fall_side recover_back recover_front",
    "carry": "carry_bind carry_move carry_turn carry_clearance carry_handoff carry_release_velocity carry_interrupt",
    "animation": "arm_counter_swing phase_match layer_ownership transition_cancel reimport_motion",
    "sprint": "sprint_start sprint_drive sprint_cruise sprint_curve sprint_finish sprint_brake sprint_speed_check",
    "shove": "push_contact push_blocked push_miss push_recovery",
    "punch": "punch_windup punch_contact punch_guard punch_miss punch_cancel punch_recover",
    "group_fight": "faction_filter reserve_slot attack_budget crowd_separation release_slot target_change encounter_end",
    "mature_scene": "verify_scene_brief presentation_choice compare_variant_outcomes clear_scene_effects",
    "limb_review": "verify_limb_bind check_signed_bends check_reach_fallback inspect_finger_chains check_wrist_twist verify_knee_direction check_ankle_roll inspect_deformed_skin check_pose_transitions replay_exported_limbs",
    "hands": "reach grip carry use release drop cancel_grip",
    "driving": "enter seated steer_left steer_right regrip brake seated_hit exit blocked_exit",
    "gear": "equip stow swap drop pickup interrupt_equip",
    "cloth_motion": "map_cloth_anchors verify_free_panel_motion cloth_layer_clearance cloth_self_contact cloth_abrupt_stop cloth_settle cloth_reset cloth_lod_transition",
    "closures": "verify_closure_state verify_closed_seams verify_free_edges verify_hardware_attachment closure_transition",
    "clothing": "fit reach_fit crouch_fit seated_fit fall_fit lod_fit",
}


def filled(value):
    return isinstance(value, str) and value.strip().lower() not in {
        "", "todo", "tbd", "pending", "unknown", "?"
    }


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def files_present(root, paths):
    if not isinstance(paths, list) or not paths:
        return False
    for name in paths:
        if not filled(name) or Path(name).is_absolute():
            return False
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file() or not path.stat().st_size:
            return False
    return True


def check(data, root):
    if not isinstance(data, dict) or not isinstance(data.get("actions"), dict):
        raise ValueError("expected an object with an actions object")
    groups, extra = data.get("groups", []), data.get("extra", [])
    for names in (groups, extra):
        if not isinstance(names, list) or not all(map(filled, names)):
            raise ValueError("groups and extra must be lists of names")
    required = set(extra)
    for group in groups:
        if group not in GROUPS:
            raise ValueError(f"unknown group {group}")
        required.update(GROUPS[group].split())
    if not required:
        raise ValueError("select groups or extra actions")
    errors = []
    for name in sorted(required.union(data["actions"])):
        row = data["actions"].get(name)
        if not filled(name) or not isinstance(row, dict):
            errors.append(f"{name}: missing or malformed action")
            continue
        for key in ("event", "driver", "contact", "exit", "test"):
            if not filled(row.get(key)):
                errors.append(f"{name}: incomplete {key}")
        for key in ("assets", "evidence"):
            if not files_present(root, row.get(key)):
                errors.append(f"{name}: missing, empty or invalid {key}")
        if row.get("status") != "pass":
            errors.append(f"{name}: status {row.get('status', 'missing')}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="show available action groups")
    parser.add_argument("record", nargs="?", type=Path)
    args = parser.parse_args()
    if args.list:
        for group, actions in GROUPS.items():
            print(f"{group}: {actions}")
        return 0
    if not args.record:
        parser.error("provide a JSON record or --list")
    try:
        data = json.loads(args.record.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        errors = check(data, args.record.resolve().parent)
    except (ValueError, OSError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 2
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print(f"{len(data['actions'])} records complete. Inspect the evidence before approval.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

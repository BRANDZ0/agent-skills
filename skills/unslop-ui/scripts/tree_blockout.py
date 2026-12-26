"""Seeded broadleaf blockout in meters. Run in fresh background Blender only."""
import argparse
import math
from pathlib import Path
import random
import sys

import bpy
from mathutils import Vector


def generate(seed, height):
    rng = random.Random(seed)
    tree = bpy.data.collections.new(f"Broadleaf_{seed}")
    bpy.context.scene.collection.children.link(tree)
    tree["seed"] = seed
    tree["height_parameter_m"] = height

    def material(name, color):
        mat = bpy.data.materials.new(name)
        mat.diffuse_color = (*color, 1)
        return mat

    bark = material("Bark", (.16, .085, .042))
    greens = [material("Leaf", c) for c in ((.08, .24, .038), (.16, .34, .056), (.24, .4, .07))]
    branches = []

    def branch(parent, index, points, radius, tip):
        key = f"wood_{len(branches):03d}"
        curve = bpy.data.curves.new(key, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = 1
        curve.bevel_resolution = 1
        curve.use_fill_caps = True
        spline = curve.splines.new("POLY")
        spline.points.add(len(points)-1)
        origin = points[0]
        for j, (point, pos) in enumerate(zip(spline.points, points)):
            point.co = (*(pos-origin), 1)
            point.radius = radius + (tip-radius)*j/(len(points)-1)
        obj = bpy.data.objects.new(key, curve)
        tree.objects.link(obj)
        obj.data.materials.append(bark)
        if parent is not None:
            obj.parent = parent
            obj["parent_point"] = index
            obj.location = origin - branches[parent["branch_id"]][1][0]
        else:
            obj.location = origin
        obj["branch_id"] = len(branches)
        obj["base_radius_m"] = radius
        obj["candidate_only"] = True
        branches.append((obj, points))
        return obj

    def leaves(twig, path):
        verts, faces = [], []
        for i in range(1, len(path)):
            for side in (-1, 1):
                origin = path[i]-path[0]
                angle = i*2.39996 + side*1.4 + rng.uniform(-.4, .4)
                direction = Vector((math.cos(angle), math.sin(angle), rng.uniform(-.55, .55)))
                direction.normalize()
                width = Vector((-math.sin(angle), math.cos(angle), rng.uniform(-.45, .45)))
                length = height*rng.uniform(.013, .024)
                mid = origin + direction*length*.48
                tip = origin + direction*length
                rib = mid + Vector((0, 0, length*.08))
                n = len(verts)
                verts.extend([origin, mid-width*length*.25, tip, mid+width*length*.25, rib])
                faces.extend((n+k, n+(k+1)%4, n+4) for k in range(4))
        mesh = bpy.data.meshes.new("Leaves")
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        obj = bpy.data.objects.new("Leaves", mesh)
        tree.objects.link(obj)
        obj.parent = twig
        obj.data.materials.append(rng.choice(greens))

    trunk = [Vector((.012*math.sin(i*.61), .009*math.sin(i*.74), i/16))*height
             for i in range(17)]
    root = branch(None, 0, trunk, .04*height, .004*height)
    for i in range(5, 16):
        angle = i*2.39996 + rng.uniform(-.22, .22)
        outward = Vector((math.cos(angle), math.sin(angle), 0))
        cross = Vector((-outward.y, outward.x, 0))
        span = height*(.09+.26*(1-i/16))*rng.uniform(.8, 1.12)
        path = [trunk[i]]
        for j in range(5):
            path.append(path[-1]+(outward+cross*rng.uniform(-.24,.24)
                        +Vector((0,0,.21+.15*j)))*span/5)
        limb = branch(root, i, path, height*.014*(1-i/24), height*.002)
        for j in range(1, 6):
            axis = (outward*.45 + cross*((-1)**j)*rng.uniform(.45, 1)
                    + Vector((0,0,rng.uniform(.35, .9)))).normalized()
            twig_path = [path[j]+axis*span*.095*k for k in range(5)]
            twig = branch(limb, j, twig_path, height*.002, height*.0004)
            leaves(twig, twig_path)
    bpy.context.view_layer.update()
    for obj, _ in branches[1:]:
        base = obj.parent.data.splines[0].points[obj["parent_point"]].co.xyz
        if (obj.matrix_world.translation - obj.parent.matrix_world @ base).length > 1e-4:
            raise RuntimeError(f"Detached branch {obj.name}")
    print(f"Verified {len(branches)-1} joins for seed {seed}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--height", type=float, default=8)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    out = args.out.resolve()
    if not bpy.app.background or bpy.data.filepath or out.exists() or out.suffix != ".blend":
        parser.error("Use fresh background Blender and a new .blend output path")
    if not .5 <= args.height <= 60:
        parser.error("Choose a trunk height between 0.5 and 60 meters")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    generate(args.seed, args.height)
    if "FINISHED" not in bpy.ops.wm.save_as_mainfile(filepath=str(out)):
        raise RuntimeError("Could not save blockout")

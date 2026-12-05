"""g8-g9 · the closing image (7.6 s): a heavy steel padlock on a chain, at night in the rain, slowly turning
toward the camera. It stays shut."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 228
sc = lib.reset(F)
sc.frame_start = 1
lib.glare(sc, size=7, threshold=0.8, mix=-0.7)
steel = lib.metal("steel", (0.62, 0.65, 0.70), 0.22)

# body
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
body = bpy.context.active_object
body.scale = (1.25, 0.5, 1.0)
bpy.ops.object.transform_apply(scale=True)
b = body.modifiers.new("b", "BEVEL")
b.width = 0.12
b.segments = 6
body.data.materials.append(steel)
bpy.ops.object.shade_smooth()
# keyhole (dark inset)
bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.06, location=(0, -0.25, -0.05), rotation=(math.pi / 2, 0, 0))
kh = bpy.context.active_object
kh.data.materials.append(lib.matte("hole", (0.01, 0.01, 0.01), 0.9))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.25, -0.2))
ks = bpy.context.active_object
ks.scale = (0.05, 0.03, 0.18)
ks.data.materials.append(kh.data.materials[0])

# shackle: a bent bar (U), closed into the body
cd = bpy.data.curves.new("sh", "CURVE")
cd.dimensions = "3D"
cd.bevel_depth = 0.1
cd.bevel_resolution = 6
sp = cd.splines.new("POLY")
pts = [(-0.42, 0, 0.3), (-0.42, 0, 0.95)]
for k in range(1, 24):
    a = math.pi - math.pi * k / 24
    pts.append((0.42 * math.cos(a), 0, 0.95 + 0.42 * math.sin(a)))
pts += [(0.42, 0, 0.95), (0.42, 0, 0.3)]
sp.points.add(len(pts) - 1)
for p, c in zip(sp.points, pts):
    p.co = (*c, 1)
sh = bpy.data.objects.new("sh", cd)
sc.collection.objects.link(sh)
sh.data.materials.append(steel)

# chain links above, through the shackle
for i in range(5):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.05,
                                     location=(0, 0, 1.45 + i * 0.36),
                                     rotation=(math.pi / 2, 0, (math.pi / 2) * (i % 2)))
    lk = bpy.context.active_object
    lk.scale = (1, 1.45, 1)
    lk.data.materials.append(steel)
    bpy.ops.object.shade_smooth()

lock = bpy.data.objects.new("lock", None)
sc.collection.objects.link(lock)
for o in [o for o in sc.objects if o.type in ("MESH", "CURVE")]:
    o.parent = lock
lib.key(lock, "rotation_euler", 1, (0, 0, math.radians(-28)))
lib.key(lock, "rotation_euler", F, (0, 0, math.radians(6)))

# rain: thin streaks falling through the frame
bpy.ops.mesh.primitive_plane_add(size=9, location=(0, -1.5, 5.5))
em = bpy.context.active_object
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=(0, 0, -50))
drop = bpy.context.active_object
drop.scale = (1, 1, 22)
drop.data.materials.append(lib.emission("rain", (0.75, 0.85, 1.0), 1.4))
ps = em.modifiers.new("rain", "PARTICLE_SYSTEM").particle_system
st = ps.settings
st.count = 4500
st.frame_start = -60
st.frame_end = F
st.lifetime = 60
st.normal_factor = 0
st.object_align_factor = (0, 0, -9)
st.render_type = "OBJECT"
st.instance_object = drop
st.particle_size = 1.0
st.use_rotations = False
st.effector_weights.gravity = 0
em.show_instancer_for_render = False
sc.render.use_motion_blur = False

# light: cold blue rim from behind, a soft key from the front left
lib.area_light((1.6, 2.4, 1.6), (math.radians(-65), 0, math.radians(150)), 2.5, 380, (0.4, 0.62, 1.0))
lib.area_light((-2.2, -2.6, 1.2), (math.radians(70), 0, math.radians(-40)), 3, 90, (0.85, 0.9, 1.0))
lib.area_light((0, 1.5, 4), (math.radians(-20), 0, 0), 2, 120, (0.5, 0.7, 1.0))

cam, tgt = lib.camera((0.3, -6.0, 1.0), (0, 0, 0.8), lens=38)
lib.key(cam, "location", 1, (0.6, -6.6, 1.2))
lib.key(cam, "location", F, (0.2, -5.4, 0.9))
cam.data.dof.use_dof = True
cam.data.dof.focus_object = body
cam.data.dof.aperture_fstop = 2.2
lib.smooth_all()

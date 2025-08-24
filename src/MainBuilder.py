# Copyright 2025 Daniel Dwek
#
# This file is part of my3Dalgos.
#
#  my3Dalgos is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  my3Dalgos is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with my3Dalgos.  If not, see <http://www.gnu.org/licenses/>.

from operator import itemgetter
import gi
gi.require_version ('Gtk', '3.0')
from gi.repository import Gtk, Gdk, Gio, GObject
from cairo import *
from UI import *
from CalcObjects import *
from my3DalgosFile import *
from DrawArea import *
from Globals import *

class MainBuilder:
    builder = None
    window = None
    lf = None
    calc = None
    drawing_area = []

    sf = 10 
    n_confs = 0
    VtxSel = []
    was_it_rotated = False
    swap_vertex = False

    def __init__ (self):
        ui = UI ()
        res = ui.register_res ('../data/ui.gresource')
        self.builder = ui.register_ui ('/org/gtk/my3Dalgos/main-window.ui')

        self.calc = CalcObjects ()
        self.window = self.builder.get_object ('main_window')
        self.window.connect ("destroy", self.destroy)
        self.window.connect ("configure-event", self.configure_cb)
        self.window.connect ("button-press-event", self.button_press_cb)
        self.window.connect ("motion-notify-event", self.motion_notify_cb)
        self.window.connect ("key-press-event", self.key_press_cb)
        da = self.builder.get_object ('drawing_0')
        da.connect_data ("draw", self.drawing_area_cb, 0)
        da.add_events (Gdk.EventMask.POINTER_MOTION_MASK)
        da.add_events (Gdk.EventMask.BUTTON_PRESS_MASK)
        da = self.builder.get_object ('drawing_1')
        da.connect_data ("draw", self.drawing_area_cb, 1)
        da = self.builder.get_object ('drawing_2')
        da.connect_data ("draw", self.drawing_area_cb, 2)
        da = self.builder.get_object ('drawing_3')
        da.connect_data ("draw", self.drawing_area_cb, 3)
        self.window.show_all ()
        ui.unregister_res (res)

    def destroy (self, *args):
        self.window.destroy ()
        Gtk.main_quit ()

    def configure_cb (self, *args):
        if (self.n_confs > 0):
            return
        else:
            self.n_confs += 1
        self.lf = my3DalgosFile ("../data/Object.my3Dalgos")
        Environment['pov'] = self.lf.get_pov ()
        for i in range (self.lf.get_n_vertex ()):
            Environment['VertexHover'].append (False)
            Environment['VertexSelect'].append (False)
            Object['vertex'].append ({})
            Object['vertex'][i] = self.lf.get_vertex (False, i)
        for i in range (self.lf.get_n_edges ()):
            Object['edge'].append ({})
            Object['edge'][i] = self.lf.get_edge (False, i)
        for i in range (self.lf.get_n_faces ()):
            Object['face'].append ({})
            Object['face'][i] = self.lf.get_face (False, i)
        for i in range (self.lf.get_n_centers ()):
            Object['center'].append ({})
            Object['center'][i] = self.lf.get_center (False, i)
        for i in range (self.lf.get_n_normals ()):
            Object['normal'].append ({})
            Object['normal'][i] = self.lf.get_normal (False, i)
        for i in range (self.lf.get_n_rotation_centers ()):
            Object['rotation_center'].append ({})
            Object['rotation_center'][i] = self.lf.get_rotation_center (True, i)
        for i in range (self.lf.get_n_rotation_normals ()):
            Object['rotation_normal'].append ({})
            Object['rotation_normal'][i] = self.lf.get_rotation_normal (True, i)

    def button_press_cb (self, *args):
        cx = 480.0 / 2.0
        cy = 270.0 / 2.0 - 64
        for i in range (len (Environment['VertexRegion'])):
            if (args[1].x >= Environment['VertexRegion'][i]['X'] + cx - 5 and
                args[1].x <  Environment['VertexRegion'][i]['X'] + cx + 5 and
                args[1].y >= Environment['VertexRegion'][i]['Y'] + cy - 5 and
                args[1].y <  Environment['VertexRegion'][i]['Y'] + cy + 5):
                Environment['VertexSelect[i]'] ^= 0x1
                if (Environment['VertexSelect[i]'] == 0x1):
                    self.VtxSel.append (i)
                break
        self.get_drawing_area(0).queue_draw ()

    def motion_notify_cb (self, *args):
        cx = 480.0 / 2.0
        cy = 270.0 / 2.0 - 64
        found = False
        for i in range (len (Environment['VertexRegion'])):
            if (args[1].x >= Environment['VertexRegion'][i]['X'] + cx - 5 and
                args[1].x <  Environment['VertexRegion'][i]['X'] + cx + 5 and
                args[1].y >= Environment['VertexRegion'][i]['Y'] + cy - 5 and
                args[1].y <  Environment['VertexRegion'][i]['Y'] + cy + 5):
                Environment['VertexHover'][i] = True
                found = True
        if (found == False):
            for i in range (len (Environment['VertexRegion'])):
                Environment['VertexHover'][i] = False
        self.get_drawing_area(0).queue_draw ()

    def rotate_edge (self, v_a, v_b, axis, angle, offset):
        if (self.swap_vertex):
            t = v_a
            v_a = v_b
            v_b = t
        # Look closely at the following situation: first, forget about the
        # difference between @vtx_b[axis] and vtx_a[axis]. Then you'll have
        # a multiplication (@Rotation[angle] * 1 / 360). Since we are at
        # the second quadrant, the minimum product we can get from it is
        # 90 / 360 = 0.25, and the maximum will be 180/360 = 0.5.
        # Now, if you go ahead with the third and fourth quadrants you'll
        # reach the maximum results faster and faster.
        # And here's what the @offset workaround comes to solve the issue.
        # Without it, each iteration over the second, third and fourth quads
        # will be animated quicker than the precedent one. So, if you don't
        # want to make a mess with numbers, update @offset to its right
        # value and then animations will have a smooth look and feel!
        vtx_a = Object['vertex'][v_a]
        vtx_b = Object['vertex'][v_b]
        vtx_a[axis] = vtx_a[axis] + (Rotation[angle] - offset) * (vtx_b[axis] - vtx_a[axis]) / 360
        Object['vertex'][v_a] = vtx_a

    # Don't waste a lot of time trying to understand how this method works,
    # because it does it, and it does it well enough. But, however, if you're
    # wondering how I got here, you must to know something important on
    # boolean algebra, logics and building of algorithms.
    # Please note that the function is extremely small, but it does not
    # mean is low-quality code. Conversely, I got this method by extending
    # each case which could happen so that I finally reduced my code using
    # abstraction and compression techniques.
    # What I've gotten is clean and there's no technical debt, it's easy to
    # read it, study it and modify it. I'm not using AI to do what I really
    # love to do and if you're going to join us on this project with
    # collaborative work, you shouldn't either!!!
    def calc_rotation (self, main_axis, /, **faces):
        if (main_axis == 'x'):
            angle = 'theta'
            axis_0 = 'y'
            axis_1 = 'z'
        elif (main_axis == 'y'):
            angle = 'psi'
            axis_0 = 'x'
            axis_1 = 'z'
        elif (main_axis == 'z'):
            angle = 'phi'
            axis_0 = 'x'
            axis_1 = 'y'

        for f in range (2):
            if (f & 1 == 0):
                face = faces['face0']
            else:
                face = faces['face1']
            face = self.lf.get_face (True, face)
            for i in range (len (face)):
                # We are not working with triangles, just rectangular faces so far
                if (Rotation[angle] >= (i + 0) * 90 and Rotation[angle] < (i + 1) * 90):
                    v_a = face[chr (((i + 0) & 3) + ord ('a'))]
                    v_b = face[chr (((i + 1) & 3) + ord ('a'))]
                    axis = axis_0
                    self.rotate_edge (v_a, v_b, axis, angle, i * 90)
                    v_a = face[chr (((i + 1) & 3) + ord ('a'))]
                    v_b = face[chr (((i + 2) & 3) + ord ('a'))]
                    axis = axis_1
                    self.rotate_edge (v_a, v_b, axis, angle, i * 90)
                    v_a = face[chr (((i + 2) & 3) + ord ('a'))]
                    v_b = face[chr (((i + 3) & 3) + ord ('a'))]
                    axis = axis_0
                    self.rotate_edge (v_a, v_b, axis, angle, i * 90)
                    v_a = face[chr (((i + 3) & 3) + ord ('a'))]
                    v_b = face[chr (((i + 0) & 3) + ord ('a'))]
                    axis = axis_1
                    self.rotate_edge (v_a, v_b, axis, angle, i * 90)

    # Why do we have both calc_rotation() to rotate object's vertices and
    # calc_rotation_entity() to rotate face centers and normals? Let's
    # look at the former one. Such a function modifies each vertex
    # of the object in just one axis at a time, while the latter does
    # it in one axis. That's because the @vtx_b[axis_0] needs to be
    # defined to a well-known value, which is the center of the next face,
    # clockwise or counter-clockwise. However, that's not needed when you
    # rotate a vertex belonging to an arbitrary face since the reference
    # point for each vertex is the following one within its own face.
    def calc_rotation_entity (self, ent_str, main_axis, /, *ref, **entity):
        if (main_axis == 'x'):
            angle = 'theta'
            axis_0 = 'y'
            axis_1 = 'z'
        elif (main_axis == 'y'):
            angle = 'psi'
            axis_0 = 'x'
            axis_1 = 'z'
        elif (main_axis == 'z'):
            angle = 'phi'
            axis_0 = 'x'
            axis_1 = 'y'

        if (ent_str == 'center'):
            method = self.lf.get_center
        else:
            method = self.lf.get_normal
        for i in range (len (entity)):
            if (Rotation[angle] >= (i + 0) * 90 and Rotation[angle] < (i + 1) * 90):
                v_a = entity[chr (((i + 1) & 3) + ord ('a'))]
                vtx_a = Object[ent_str][v_a]
                vtx_b = method (False, ref[0])
                vtx_a[axis_0] = vtx_a[axis_0] + (Rotation[angle] - i * 90) * (vtx_b[axis_0] - vtx_a[axis_0]) / 360
                vtx_a[axis_1] = vtx_a[axis_1] + (Rotation[angle] - i * 90) * (vtx_b[axis_1] - vtx_a[axis_1]) / 360
                Object[ent_str][v_a] = vtx_a
                v_a = entity[chr (((i + 2) & 3) + ord ('a'))]
                vtx_a = Object[ent_str][v_a]
                vtx_b = method (False, ref[1])
                vtx_a[axis_0] = vtx_a[axis_0] + (Rotation[angle] - i * 90) * (vtx_b[axis_0] - vtx_a[axis_0]) / 360
                vtx_a[axis_1] = vtx_a[axis_1] + (Rotation[angle] - i * 90) * (vtx_b[axis_1] - vtx_a[axis_1]) / 360
                Object[ent_str][v_a] = vtx_a
                v_a = entity[chr (((i + 3) & 3) + ord ('a'))]
                vtx_a = Object[ent_str][v_a]
                vtx_b = method (False, ref[2])
                vtx_a[axis_0] = vtx_a[axis_0] + (Rotation[angle] - i * 90) * (vtx_b[axis_0] - vtx_a[axis_0]) / 360
                vtx_a[axis_1] = vtx_a[axis_1] + (Rotation[angle] - i * 90) * (vtx_b[axis_1] - vtx_a[axis_1]) / 360
                Object[ent_str][v_a] = vtx_a
                v_a = entity[chr (((i + 0) & 3) + ord ('a'))]
                vtx_a = Object[ent_str][v_a]
                vtx_b = method (False, ref[3])
                vtx_a[axis_0] = vtx_a[axis_0] + (Rotation[angle] - i * 90) * (vtx_b[axis_0] - vtx_a[axis_0]) / 360
                vtx_a[axis_1] = vtx_a[axis_1] + (Rotation[angle] - i * 90) * (vtx_b[axis_1] - vtx_a[axis_1]) / 360
                Object[ent_str][v_a] = vtx_a

    def misc_remove_duplicates (self, src_lst, ref_lst):
        i = 0
        while (len (src_lst) != len (ref_lst)):
            try:
                if (src_lst[i][1] == src_lst[i + 1][1] and src_lst[i][0] == src_lst[i + 1][0]):
                    del src_lst[i + 1]
                    i -= 1
            except IndexError:
                i = 0
            i += 1

    def get_drawing_area (self, n):
        return self.builder.get_object ('drawing_' + str (n))

    def drawing_area_cb (self, *args):
        # args -> [0]: DrawingArea, [1]: cairo.Context, [2]: user_data
        if (args[2] > 0):
            return
        cr = args[1]
        self.cr = cr
        cr.save ()
        cr.set_source_rgba (0.1, 0.1, 0.1, 1.0)
        cr.paint ()
        del self.drawing_area[3:]
        kwargs = { 'cr': cr, 'drawing_id': args[2] }
        self.drawing_area.append (DrawArea (**kwargs))
        cr.save ()

        for i in (('x', 0, 1), ('y', 2, 3), ('z', 4, 5)):
            self.calc_rotation (i[0], **{ 'face0': i[1], 'face1': i[2] })
        for i in (('x', 0), ('y', 1), ('z', 2)):
            args = self.lf.get_rotation_center (True, i[1]).values ()
            kwargs = self.lf.get_rotation_center (True, i[1])
            self.calc_rotation_entity ('center', i[0], *args, **kwargs)
            args = self.lf.get_rotation_normal (True, i[1]).values ()
            kwargs = self.lf.get_rotation_normal (True, i[1])
            self.calc_rotation_entity ('normal', i[0], *args, **kwargs)

        # Take a look at CalcObjects.py to find the reasons we found to
        # make @self.calc.order_to_fill works fine
        kwargs = {}
        del Object['faces_order'][:]
        for ref in range (6):
            for face_to_try in range (6):
                if (ref != face_to_try):
                    kwargs['x0'] = Object['center'][face_to_try]['x']
                    kwargs['y0'] = Object['center'][face_to_try]['y']
                    kwargs['z0'] = Object['center'][face_to_try]['z']
                    kwargs['x1'] = Object['normal'][ref]['x']
                    kwargs['y1'] = Object['normal'][ref]['y']
                    kwargs['z1'] = Object['normal'][ref]['z']
                    face = self.calc.get_face (**Object['face'][ref])
                    kwargs['coords_x0'] = face['x0']
                    kwargs['coords_y0'] = face['y0']
                    kwargs['coords_x1'] = face['x1']
                    kwargs['coords_y1'] = face['y1']
                    kwargs['coords_x2'] = face['x2']
                    kwargs['coords_y2'] = face['y2']
                    kwargs['coords_x3'] = face['x3']
                    kwargs['coords_y3'] = face['y3']
                    self.calc.order_to_fill (face_to_try, ref, **kwargs)
        Object['faces_order'] = sorted (Object['faces_order'], key = itemgetter (1, 0), reverse = True)
        self.misc_remove_duplicates (Object['faces_order'], Object['face'])
        for i in range (len (Object['faces_order'])):
            n_face = Object['faces_order'][i][0]
            self.drawing_area[0].render_face (self.lf.get_face (True, n_face), n_face)

        Environment['pov'] = self.lf.get_pov ()
        self.drawing_area[0].render_pov (**Environment['pov'])
        cr.restore ()

    def key_press_cb (self, *args):
        kv = args[1].get_keyval ()
        if (kv.keyval > 0xff):
            return
        skip_frames = 3
        match (kv.keyval).to_bytes ():
            case b'd':
                Translation['pov']['z_tr'] += 0.1
                Translation['object']['y_tr'] -= 0.5
                self.was_it_rotated = False
            case b'a':
                Translation['pov']['z_tr'] -= 0.1
                Translation['object']['y_tr'] += 0.5
                self.was_it_rotated = False
            case b's':
                Translation['pov']['y_tr'] += 0.1
                Translation['object']['z_tr'] -= 0.5
                self.was_it_rotated = False
            case b'w':
                Translation['pov']['y_tr'] -= 0.1
                Translation['object']['z_tr'] += 0.5
                self.was_it_rotated = False
            case b'l':
                Translation['pov']['x_tr'] -= 0.025
                Translation['object']['x_tr'] -= 0.1
                self.was_it_rotated = False
            case b'p':
                Translation['pov']['x_tr'] += 0.025
                Translation['object']['x_tr'] += 0.1
                self.was_it_rotated = False
            case b'n':
                if (Rotation['phi'] <= 360 - 2 * skip_frames):
                    Rotation['phi'] += skip_frames
                    self.was_it_rotated = True
                else:
                    # By setting @self.was_it_rotated to False we can keep
                    # the original aspect ratio and we avoid the shrinking
                    # effect that we can see lap after lap if we do not. It's
                    # like a correction factor, think on it like this
                    Rotation['phi'] = 0
                    self.was_it_rotated = False
                self.swap_vertex = False
            case b'm':
                if (Rotation['phi'] > 0):
                    Rotation['phi'] -= skip_frames
                    self.was_it_rotated = True
                else:
                    Rotation['phi'] = 360 - skip_frames
                    self.was_it_rotated = False
                self.swap_vertex = True
            case b'v':
                if (Rotation['psi'] <= 360 - 2 * skip_frames):
                    Rotation['psi'] += skip_frames
                    self.was_it_rotated = True
                else:
                    Rotation['psi'] = 0
                    self.was_it_rotated = False
                self.swap_vertex = False
            case b'b':
                if (Rotation['psi'] > 0):
                    Rotation['psi'] -= skip_frames
                    self.was_it_rotated = True
                else:
                    Rotation['psi'] = 360 - skip_frames
                    self.was_it_rotated = False
                self.swap_vertex = True
            case b'x':
                if (Rotation['theta'] <= 360 - 2 * skip_frames):
                    Rotation['theta'] += skip_frames
                    self.was_it_rotated = True
                else:
                    Rotation['theta'] = 0
                    self.was_it_rotated = False
                self.swap_vertex = False
            case b'c':
                if (Rotation['theta'] > 0):
                    Rotation['theta'] -= skip_frames
                    self.was_it_rotated = True
                else:
                    Rotation['theta'] = 360 - skip_frames
                    self.was_it_rotated = False
                self.swap_vertex = True

        kwargs = self.lf.get_pov ()
        kwargs['x'] += Translation['pov']['x_tr']
        kwargs['y'] += Translation['pov']['y_tr']
        kwargs['z'] += Translation['pov']['z_tr']
        Environment['pov'] = kwargs

        if (self.was_it_rotated == False):
            for i in range (self.lf.get_n_vertex ()):
                tr_kwargs = self.lf.get_vertex (False, i)
                tr_kwargs['x'] += 0.1
                tr_kwargs['y'] += Translation['object']['y_tr']
                tr_kwargs['z'] += Translation['object']['z_tr']
                Object['vertex'][i] = tr_kwargs
            for i in range (self.lf.get_n_edges ()):
                tr_kwargs = self.lf.get_edge (False, i)
                tr_kwargs['x0'] += 0.1
                tr_kwargs['x1'] += Translation['object']['x_tr']
                tr_kwargs['y0'] += Translation['object']['y_tr']
                tr_kwargs['y1'] += 0.1
                tr_kwargs['z0'] += Translation['object']['z_tr']
                tr_kwargs['z1'] += Translation['object']['z_tr']
                Object['edge'][i] = tr_kwargs
            for i in range (self.lf.get_n_centers ()):
                tr_kwargs = self.lf.get_center (False, i)
                tr_kwargs['x'] += 0.1
                tr_kwargs['y'] += Translation['object']['y_tr']
                tr_kwargs['z'] += Translation['object']['z_tr']
                Object['center'][i] = tr_kwargs
            for i in range (self.lf.get_n_normals ()):
                tr_kwargs = self.lf.get_normal (False, i)
                tr_kwargs['x'] += 0.1
                tr_kwargs['y'] += Translation['object']['y_tr']
                tr_kwargs['z'] += Translation['object']['z_tr']
                Object['normal'][i] = tr_kwargs

        self.get_drawing_area(0).queue_draw ()

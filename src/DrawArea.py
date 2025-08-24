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

from math import pi, sin, cos
from gi.repository import Gtk
import cairo
from CalcObjects import *
from Globals import *

class DrawArea:
    cr = None
    calc = None
    drawing_id = -1
    sf = 10
    pov_angle = 30
    end_of_race_30 = True
    end_of_race_150 = False

    def __init__ (self, **args):
        for k, v in args.items ():
            setattr (self, k, v)
        self.calc = CalcObjects ()
        self.fill_bg ()

    def fill_bg (self):
        self.cr.save ()
        self.cr.set_source_rgba (0.1, 0.1, 0.1, 1.0)
        self.cr.paint ()
        self.cr.restore ()

    def render_pov (self, /, **kwargs):
        cx = 480.0 / 2.0
        cy = 270.0 / 2.0
        self.cr.save ()
        self.cr.set_source_rgba (1.0, 1.0, 1.0, 1.0)

        pov = self.calc.get_pov (**kwargs)
        self.cr.move_to (cx + pov['x'] - self.sf / 2 + 10 * cos (-1 * self.pov_angle * pi / 180.0),
                         cy + pov['y'] - self.sf / 2 + 10 * sin (-1 * self.pov_angle * pi / 180.0))
        self.cr.rel_line_to (self.sf, self.sf)
        self.cr.move_to (cx + pov['x'] - self.sf / 2 + 10 * cos (-1 * self.pov_angle * pi / 180.0),
                         cy + pov['y'] + self.sf / 2 + 10 * sin (-1 * self.pov_angle * pi / 180.0))
        self.cr.rel_line_to (self.sf, -1 * self.sf)
        self.cr.stroke ()

        if (self.pov_angle >= 30 and self.pov_angle < 150):
            if (self.end_of_race_30 == True):
                self.pov_angle += 15
            if (self.end_of_race_150 == True):
                self.pov_angle -= 15
        elif (self.pov_angle >= 150):
            self.end_of_race_30 = False
            self.end_of_race_150 = True
            self.pov_angle -= 15
        elif (self.pov_angle < 30):
            self.end_of_race_30 = True
            self.end_of_race_150 = False
            self.pov_angle += 15

        self.cr.stroke ()
        self.cr.restore ()

    # And here is where we render each face according to which faces
    # should be filled first and most likely they were hidden by the
    # last faces to draw
    def render_face (self, numbers, n_face):
        vtx_a = {}
        vtx_b = {}
        vtx_c = {}
        vtx_d = {}
        if (len (numbers) != 0):
            face_vertex = numbers
        match (n_face):
            case 0:
                self.cr.set_source_rgba (1.0, 0.0, 0.0, 1.0)
            case 1:
                self.cr.set_source_rgba (0.0, 1.0, 0.0, 1.0)
            case 2:
                self.cr.set_source_rgba (1.0, 1.0, 0.0, 1.0)
            case 3:
                self.cr.set_source_rgba (0.0, 0.0, 1.0, 1.0)
            case 4:
                self.cr.set_source_rgba (0.0, 1.0, 1.0, 1.0)
            case 5:
                self.cr.set_source_rgba (1.0, 0.0, 1.0, 1.0)

        vtx_a['x'] = Object['vertex'][face_vertex['a']]['x']
        vtx_a['y'] = Object['vertex'][face_vertex['a']]['y']
        vtx_a['z'] = Object['vertex'][face_vertex['a']]['z']
        vtx_b['x'] = Object['vertex'][face_vertex['b']]['x']
        vtx_b['y'] = Object['vertex'][face_vertex['b']]['y']
        vtx_b['z'] = Object['vertex'][face_vertex['b']]['z']
        vtx_c['x'] = Object['vertex'][face_vertex['c']]['x']
        vtx_c['y'] = Object['vertex'][face_vertex['c']]['y']
        vtx_c['z'] = Object['vertex'][face_vertex['c']]['z']
        vtx_d['x'] = Object['vertex'][face_vertex['d']]['x']
        vtx_d['y'] = Object['vertex'][face_vertex['d']]['y']
        vtx_d['z'] = Object['vertex'][face_vertex['d']]['z']

        vtx_a = self.calc.get_vertex (**vtx_a)
        vtx_b = self.calc.get_vertex (**vtx_b)
        vtx_c = self.calc.get_vertex (**vtx_c)
        vtx_d = self.calc.get_vertex (**vtx_d)
        self.cr.move_to (240.0 + vtx_a['x'], 135.0 + vtx_a['y'])
        self.cr.line_to (240.0 + vtx_b['x'], 135.0 + vtx_b['y'])
        self.cr.line_to (240.0 + vtx_c['x'], 135.0 + vtx_c['y'])
        self.cr.line_to (240.0 + vtx_d['x'], 135.0 + vtx_d['y'])
        self.cr.line_to (240.0 + vtx_a['x'], 135.0 + vtx_a['y'])
        self.cr.fill ()

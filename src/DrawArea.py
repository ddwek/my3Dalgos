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
        self.cr.rectangle (0, 0, 480, 270)
        self.cr.fill ()
        self.cr.restore ()

    def render_pov (self, /, **kwargs):
        cx = 480.0 / 2.0
        cy = 270.0 / 2.0
        self.cr.save ()
        self.cr.set_source_rgba (1.0, 1.0, 1.0, 1.0)

        pov = self.calc.get_pov (False, **kwargs)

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

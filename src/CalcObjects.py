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

from math import sqrt
from Globals import *

# Regardless of we want to render a point, line or face as 2D entities,
# we're going to use a linear transformation from R3 to R2 whose formula are
# defined below. In these calculations, we represent the 'y' axis as the
# line varying its value from left to right and vice versa, the 'z' axis as
# the line varying vertically and, the most important, the 'x' axis as the
# line which is going right straight to you making it feel like the 3D
# representation is done in the right way.
#
# Inside the following methods you'll find six equations to convert a 3D
# point to a 2D point, lines or faces. If you want to know where the
# @rel_x / @rel_y lists come from, you must to know that the process to get
# them was not so easy as they look now. At first, I tried to solve the
# problem of 3D representation by using sin, cos and changing angles. It
# didn't work. Then I thought that we could use projection vectors but
# the problems keep living there. Almost ending, I found the three equations
# for rotating objects by using a cofactor matrix and determinants = 1
# (e.g., ax1 * by2 - ax2 * by1, for 'z' axis rotation), but most of the
# times I tried to use them I noticed how deformed my objects become into.
# So I keep using these formulas that I found them useful for me and now
# there's no shear effect or similar deformation when rotating the object.
class CalcObjects:
    sf = 10

    def get_2D_point (self, raw_data, is_pov, /, **kwargs):
        if (raw_data == True):
            return kwargs
        rel_x = [ 0, 0, 0 ]
        rel_y = [ 0, 0, 0 ]
        if (is_pov):
            tr = Translation['pov']
        else:
            tr = Translation['object']

        rel_x[0] = kwargs['y'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['z_tr']
        rel_y[0] = tr['y_tr']
        rel_x[1] = tr['z_tr']
        rel_y[1] = -1 * kwargs['z'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['y_tr']
        rel_x[2] = (rel_x[0] + rel_x[1]) * kwargs['x']
        rel_y[2] = (rel_y[0] + rel_y[1]) * kwargs['x']
        x = (rel_x[0] + rel_x[1] + rel_x[2])
        y = (rel_y[0] + rel_y[1] + rel_y[2])
        return { 'x': x, 'y': y }

    def get_2D_line (self, raw_data, /, **kwargs):
        if (raw_data == True):
            return kwargs
        rel_x = [ 0, 0, 0 ]
        rel_y = [ 0, 0, 0 ]
        tr = Translation['object']

        rel_x[0] = kwargs['y0'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['z_tr']
        rel_y[0] = tr['y_tr']
        rel_x[1] = tr['z_tr']
        rel_y[1] = -1 * kwargs['z0'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['y_tr']
        rel_x[2] = (rel_x[0] + rel_x[1]) * kwargs['x0']
        rel_y[2] = (rel_y[0] + rel_y[1]) * kwargs['x0']
        x0 = (rel_x[0] + rel_x[1] + rel_x[2])
        y0 = (rel_y[0] + rel_y[1] + rel_y[2])

        rel_x[0] = kwargs['y1'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['z_tr']
        rel_y[0] = tr['y_tr']
        rel_x[1] = tr['z_tr']
        rel_y[1] = -1 * kwargs['z1'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['y_tr']
        rel_x[2] = (rel_x[0] + rel_x[1]) * kwargs['x1']
        rel_y[2] = (rel_y[0] + rel_y[1]) * kwargs['x1']
        x1 = (rel_x[0] + rel_x[1] + rel_x[2])
        y1 = (rel_y[0] + rel_y[1] + rel_y[2])
        return { 'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1 }

    def get_2D_face (self, raw_data, /, **kwargs):
        if (raw_data == True):
            return kwargs
        rel_x = [ 0, 0, 0 ]
        rel_y = [ 0, 0, 0 ]
        tr = Translation['object']

        rel_x[0] = kwargs['y0'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['z_tr']
        rel_y[0] = tr['y_tr']
        rel_x[1] = tr['z_tr']
        rel_y[1] = -1 * kwargs['z0'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['y_tr']
        rel_x[2] = (rel_x[0] + rel_x[1]) * kwargs['x0']
        rel_y[2] = (rel_y[0] + rel_y[1]) * kwargs['x0']
        x0 = (rel_x[0] + rel_x[1] + rel_x[2])
        y0 = (rel_y[0] + rel_y[1] + rel_y[2])

        rel_x[0] = kwargs['y1'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['z_tr']
        rel_y[0] = tr['y_tr']
        rel_x[1] = tr['z_tr']
        rel_y[1] = -1 * kwargs['z1'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['y_tr']
        rel_x[2] = (rel_x[0] + rel_x[1]) * kwargs['x1']
        rel_y[2] = (rel_y[0] + rel_y[1]) * kwargs['x1']
        x1 = (rel_x[0] + rel_x[1] + rel_x[2])
        y1 = (rel_y[0] + rel_y[1] + rel_y[2])

        rel_x[0] = kwargs['y2'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['z_tr']
        rel_y[0] = tr['y_tr']
        rel_x[1] = tr['z_tr']
        rel_y[1] = -1 * kwargs['z2'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['y_tr']
        rel_x[2] = (rel_x[0] + rel_x[1]) * kwargs['x2']
        rel_y[2] = (rel_y[0] + rel_y[1]) * kwargs['x2']
        x2 = (rel_x[0] + rel_x[1] + rel_x[2])
        y2 = (rel_y[0] + rel_y[1] + rel_y[2])

        rel_x[0] = kwargs['y3'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['z_tr']
        rel_y[0] = tr['y_tr']
        rel_x[1] = tr['z_tr']
        rel_y[1] = -1 * kwargs['z3'] * tr['x_tr'] * self.sf * Zoom['yz'] + tr['y_tr']
        rel_x[2] = (rel_x[0] + rel_x[1]) * kwargs['x3']
        rel_y[2] = (rel_y[0] + rel_y[1]) * kwargs['x3']
        x3 = (rel_x[0] + rel_x[1] + rel_x[2])
        y3 = (rel_y[0] + rel_y[1] + rel_y[2])
        return { 'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1,
                 'x2': x2, 'y2': y2, 'x3': x3, 'y3': y3 }

    def get_pov (self, raw_data, /, **kwargs):
        return self.get_2D_point (raw_data, True, **kwargs)

    def get_vertex (self, raw_data, /, **kwargs):
        return self.get_2D_point (raw_data, False, **kwargs)

    def get_edge (self, raw_data, /, **kwargs):
        return self.get_2D_line (raw_data, **kwargs)

    def get_face (self, raw_data, /, **kwargs):
        return self.get_2D_face (raw_data, **kwargs)

    def get_center (self, raw_data, /, **kwargs):
        return self.get_2D_point (raw_data, False, **kwargs)

    def get_normal (self, raw_data, /, **kwargs):
        return self.get_2D_point (raw_data, False, **kwargs)

    def order_to_fill (self, face, ref, /, **kwargs):
        new = 0
        old = 0
        step = 10
        dstep = -1

        match (face):
            case 0:
                color = 'red'
            case 1:
                color = 'green'
            case 2:
                color = 'blue'
            case 3:
                color = 'yellow'
            case 4:
                color = 'magenta'
            case 5:
                color = 'cyan'

        cnt_x = kwargs['x0'] # face
        cnt_y = kwargs['y0']
        cnt_z = kwargs['z0']
        nml_x = kwargs['x1'] # ref
        nml_y = kwargs['y1']
        nml_z = kwargs['z1']
        pov_x = Environment['pov']['x']
        pov_y = Environment['pov']['y']
        pov_z = Environment['pov']['z']

        center = { 'x': cnt_x, 'y': cnt_y, 'z': cnt_z }
        pov = { 'x': pov_x, 'y': pov_y, 'z': pov_z }

        # Okay, you ended up here wondering how the following lines work for
        # solving the problem of the last face to fill. At first, you should
        # have some knowledges on Linear Algebra and Analytical Geometry. If
        # you do, then I'll tell you all about my approach.
        # All what we have to do is find out if there is some intersection
        # between a straight line and a 2D plain. If does, then you maybe have
        # found a face which has to be drawn first (because the other face is
        # hiding it). In order to do this, we'll make the cross product between
        # two vectors to generate the normal vector of the plain and then
        # we'll try to solve the plain equation (i.e., Ax + By + Cz + D = 0)
        # or at least figure it out whether each iteration over the line
        # approximates well enough for us to say "Yay, it works!"
        for i in range (step):
            xr = cnt_x + i * step
            yr = cnt_y + i * step
            zr = cnt_z + i * step
            old = new
            if (dstep != i):
                dstep = i
                new = nml_x * (cnt_x - xr) + nml_y * (cnt_y - yr) + nml_z * (cnt_z - zr)
            else:
                old = new
            if ((old < 0.0 and new > 0.0) or (old >= 0.0 and new <= 0.0)):
                cnt = self.get_vertex (False, **center)
                if not (cnt['x'] >= kwargs['coords_x0'] and cnt['x'] <= kwargs['coords_x1'] and
                        cnt['y'] >= kwargs['coords_y0'] and cnt['y'] <= kwargs['coords_y1']):
                    absv = sqrt ((pov['x'] - center['x']) ** 2 + (pov['y'] - center['y']) ** 2 + (pov['z'] - center['z']) ** 2)
                    Object['fill_lst'].append ((face, color, absv))
                    break

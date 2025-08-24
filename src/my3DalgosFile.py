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

class my3DalgosFile ():
    pov = {}
    vertex = []
    edge = []
    face = []
    center = []
    normal = []
    rotation_center = []
    rotation_normal = []

    # By the time I realized that Python has built-in support for .csv
    # parsing, I'd already written my own methods to do that and now
    # there's no problem when parsing a well formed object data file
    def __init__ (self, my3Dalgos_file):
        data = self.load_file (my3Dalgos_file)
        self.load_sect (data, "Pov", 2)
        self.load_sect (data, "Vertex", 2)
        self.load_sect (data, "Edge", 1)
        self.load_sect (data, "Face", 3)
        self.load_sect (data, "Center", 2)
        self.load_sect (data, "Normal", 2)
        self.load_sect (data, "RotationCenter", 3)
        self.load_sect (data, "RotationNormal", 3)

    def load_file (self, my3Dalgos_file):
        with open (my3Dalgos_file, 'r') as f:
            file_data = f.read ()
            while read_data := f.readline ():
                if (len (read_data) > 1):
                    print (read_data, end = '')
        return file_data

    def load_sect (self, text, sect, commas):
        if (sect == "Pov"):
            sect_str = "[Pov = "
        elif (sect == "Vertex"):
            sect_str = "[Vertex = "
        elif (sect == "Edge"):
            sect_str = "[Edge = "
        elif (sect == "Face"):
            sect_str = "[Face = "
        elif (sect == "Center"):
            sect_str = "[Center = "
        elif (sect == "Normal"):
            sect_str = "[Normal = "
        elif (sect == "RotationCenter"):
            sect_str = "[RotationCenter = "
        elif (sect == "RotationNormal"):
            sect_str = "[RotationNormal = "

        s = text.find (sect_str)
        e = text.find ("]", s)
        digits = str ("")
        for i in range (s, e):
            if (text[i].isdigit ()):
                digits += text[i]
        total = int (digits)

        if (sect == "Pov"):
            keyword = 'pov'
            exp_type = 'float'
        elif (sect == "Vertex"):
            keyword = 'vertex'
            exp_type = 'float'
        elif (sect == "Edge"):
            keyword = 'edge'
            exp_type = 'int'
        elif (sect == "Face"):
            keyword = 'face'
            exp_type = 'int'
        elif (sect == "Center"):
            keyword = 'center'
            exp_type = 'float'
        elif (sect == "Normal"):
            keyword = 'normal'
            exp_type = 'float'
        elif (sect == "RotationCenter"):
            keyword = 'rotation_center'
            exp_type = 'int'
        elif (sect == "RotationNormal"):
            keyword = 'rotation_normal'
            exp_type = 'int'

        n_commas = 0
        digits = ""
        values = []
        for i in range (total):
            s = text.find ("(", e)
            e = text.find (")", s)
            for j in range (s, e + 1):
                if (text[j].isdigit () or text[j] == '-' or text[j] == '.' or text[j] == ' '):
                    digits += text[j]
                elif (text[j] == ',' or text[j] == ')'):
                    if (n_commas < commas + 1):
                        digits = digits.strip (' ')
                        if (exp_type == "float"):
                            values += [float (digits) for i in range (1)]
                        else:
                            values += [int (digits) for i in range (1)]
                        n_commas += 1
                    else:
                        if (keyword == 'pov'):
                            self.pov = dict (zip ('xyz', values))
                        elif (keyword == 'vertex'):
                            self.vertex.append (dict (zip ('xyz', values)))
                        elif (keyword == 'edge'):
                            self.edge.append (dict (zip ('ab', values)))
                        elif (keyword == 'face'):
                            self.face.append (dict (zip ('abcd', values)))
                        elif (keyword == 'center'):
                            self.center.append (dict (zip ('xyz', values)))
                        elif (keyword == 'normal'):
                            self.normal.append (dict (zip ('xyz', values)))
                        elif (keyword == 'rotation_center'):
                            self.rotation_center.append (dict (zip ('abcd', values)))
                        elif (keyword == 'rotation_normal'):
                            self.rotation_normal.append (dict (zip ('abcd', values)))
                        del values[:]
                        n_commas = 0
                    digits = ""

    def get_pov (self):
        x = self.pov['x']
        y = self.pov['y']
        z = self.pov['z']
        return { 'x': x, 'y': y, 'z': z }

    def get_n_vertex (self):
        return len (self.vertex)

    def get_vertex (self, numbers, n_vtx):
        if (numbers == True):
            return self.vertex[n_vtx]
        x = self.vertex[n_vtx]['x']
        y = self.vertex[n_vtx]['y']
        z = self.vertex[n_vtx]['z']
        return { 'x': x, 'y': y, 'z': z }

    def get_n_edges (self):
        return len (self.edge)

    def get_edge (self, numbers, n_edge):
        if (numbers == True):
            return self.edge[n_edge]
        x0 = self.vertex[self.edge[n_edge]['a']]['x']
        y0 = self.vertex[self.edge[n_edge]['a']]['y']
        z0 = self.vertex[self.edge[n_edge]['a']]['z']
        x1 = self.vertex[self.edge[n_edge]['b']]['x']
        y1 = self.vertex[self.edge[n_edge]['b']]['y']
        z1 = self.vertex[self.edge[n_edge]['b']]['z']
        kwargs = { 'x0': x0, 'y0': y0, 'z0': z0, 'x1': x1, 'y1': y1, 'z1': z1 }
        return kwargs

    def get_n_faces (self):
        return len (self.face)

    def get_face (self, numbers, n_face):
        if (numbers == True):
            return self.face[n_face]
        x0 = self.vertex[self.face[n_face]['a']]['x']
        y0 = self.vertex[self.face[n_face]['a']]['y']
        z0 = self.vertex[self.face[n_face]['a']]['z']

        x1 = self.vertex[self.face[n_face]['b']]['x']
        y1 = self.vertex[self.face[n_face]['b']]['y']
        z1 = self.vertex[self.face[n_face]['b']]['z']

        x2 = self.vertex[self.face[n_face]['c']]['x']
        y2 = self.vertex[self.face[n_face]['c']]['y']
        z2 = self.vertex[self.face[n_face]['c']]['z']

        x3 = self.vertex[self.face[n_face]['d']]['x']
        y3 = self.vertex[self.face[n_face]['d']]['y']
        z3 = self.vertex[self.face[n_face]['d']]['z']
        kwargs = { 'x0': x0, 'y0': y0, 'z0': z0,
                   'x1': x1, 'y1': y1, 'z1': z1,
                   'x2': x2, 'y2': y2, 'z2': z2,
                   'x3': x3, 'y3': y3, 'z3': z3 }
        return kwargs

    def get_n_centers (self):
        return len (self.center)

    def get_center (self, numbers, n_center):
        if (numbers == True):
            return self.center[n_center]
        x = self.center[n_center]['x']
        y = self.center[n_center]['y']
        z = self.center[n_center]['z']
        return { 'x': x, 'y': y, 'z': z }

    def get_n_normals (self):
        return len (self.normal)

    def get_normal (self, numbers, n_normal):
        if (numbers == True):
            return self.normal[n_normal]
        x = self.normal[n_normal]['x']
        y = self.normal[n_normal]['y']
        z = self.normal[n_normal]['z']
        return { 'x': x, 'y': y, 'z': z }

    def get_n_rotation_centers (self):
        return len (self.rotation_center)

    def get_rotation_center (self, numbers, n_face):
        if (numbers == True):
            return self.rotation_center[n_face]
        x0 = self.vertex[self.rotation_center[n_face]['a']]['x']
        y0 = self.vertex[self.rotation_center[n_face]['a']]['y']
        z0 = self.vertex[self.rotation_center[n_face]['a']]['z']

        x1 = self.vertex[self.rotation_center[n_face]['b']]['x']
        y1 = self.vertex[self.rotation_center[n_face]['b']]['y']
        z1 = self.vertex[self.rotation_center[n_face]['b']]['z']

        x2 = self.vertex[self.rotation_center[n_face]['c']]['x']
        y2 = self.vertex[self.rotation_center[n_face]['c']]['y']
        z2 = self.vertex[self.rotation_center[n_face]['c']]['z']

        x3 = self.vertex[self.rotation_center[n_face]['d']]['x']
        y3 = self.vertex[self.rotation_center[n_face]['d']]['y']
        z3 = self.vertex[self.rotation_center[n_face]['d']]['z']
        kwargs = { 'x0': x0, 'y0': y0, 'z0': z0,
                   'x1': x1, 'y1': y1, 'z1': z1,
                   'x2': x2, 'y2': y2, 'z2': z2,
                   'x3': x3, 'y3': y3, 'z3': z3 }
        return kwargs

    def get_n_rotation_normals (self):
        return len (self.rotation_normal)

    def get_rotation_normal (self, numbers, n_face):
        if (numbers == True):
            return self.rotation_normal[n_face]
        x0 = self.vertex[self.rotation_normal[n_face]['a']]['x']
        y0 = self.vertex[self.rotation_normal[n_face]['a']]['y']
        z0 = self.vertex[self.rotation_normal[n_face]['a']]['z']

        x1 = self.vertex[self.rotation_normal[n_face]['b']]['x']
        y1 = self.vertex[self.rotation_normal[n_face]['b']]['y']
        z1 = self.vertex[self.rotation_normal[n_face]['b']]['z']

        x2 = self.vertex[self.rotation_normal[n_face]['c']]['x']
        y2 = self.vertex[self.rotation_normal[n_face]['c']]['y']
        z2 = self.vertex[self.rotation_normal[n_face]['c']]['z']

        x3 = self.vertex[self.rotation_normal[n_face]['d']]['x']
        y3 = self.vertex[self.rotation_normal[n_face]['d']]['y']
        z3 = self.vertex[self.rotation_normal[n_face]['d']]['z']
        kwargs = { 'x0': x0, 'y0': y0, 'z0': z0,
                   'x1': x1, 'y1': y1, 'z1': z1,
                   'x2': x2, 'y2': y2, 'z2': z2,
                   'x3': x3, 'y3': y3, 'z3': z3 }
        return kwargs

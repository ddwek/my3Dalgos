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
    _object_data = {}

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

        s = text.find (sect_str)
        e = text.find ("]", s)
        digits = str ("")
        for i in range (s, e):
            if (text[i].isdigit ()):
                digits += text[i]
        total = int (digits)

        if (sect == "Pov"):
            dict_str = 'pov_data'
            exp_type = 'float'
        elif (sect == "Vertex"):
            dict_str = 'vtx_data'
            exp_type = 'float'
        elif (sect == "Edge"):
            dict_str = 'edg_data'
            exp_type = 'int'
        elif (sect == "Face"):
            dict_str = 'fce_data'
            exp_type = 'int'
        elif (sect == "Center"):
            dict_str = 'cnt_data'
            exp_type = 'float'
        elif (sect == "Normal"):
            dict_str = 'nml_data'
            exp_type = 'float'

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
                        self._object_data[dict_str] = values
                        n_commas = 0
                    digits = ""

    def get_pov (self):
        x = self._object_data['pov_data'][0]
        y = self._object_data['pov_data'][1]
        z = self._object_data['pov_data'][2]
        return { 'x': x, 'y': y, 'z': z }

    # This is going to change in future versions due to it only works with
    # large lists where we save the info for each vertex / edge / face as
    # data to be deserialized after
    def get_n_vertex (self):
        return len (self._object_data['vtx_data']) // 3

    def get_vertex (self, n_vtx):
        x = self._object_data['vtx_data'][n_vtx * 3 + 0]
        y = self._object_data['vtx_data'][n_vtx * 3 + 1]
        z = self._object_data['vtx_data'][n_vtx * 3 + 2]
        return { 'x': x, 'y': y, 'z': z }

    def get_n_edges (self):
        return len (self._object_data['edg_data']) // 2

    def get_edge (self, n_edge):
        x0 = self._object_data['vtx_data'][self._object_data['edg_data'][n_edge * 2 + 0] * 3 + 0]
        y0 = self._object_data['vtx_data'][self._object_data['edg_data'][n_edge * 2 + 0] * 3 + 1]
        z0 = self._object_data['vtx_data'][self._object_data['edg_data'][n_edge * 2 + 0] * 3 + 2]

        x1 = self._object_data['vtx_data'][self._object_data['edg_data'][n_edge * 2 + 1] * 3 + 0]
        y1 = self._object_data['vtx_data'][self._object_data['edg_data'][n_edge * 2 + 1] * 3 + 1]
        z1 = self._object_data['vtx_data'][self._object_data['edg_data'][n_edge * 2 + 1] * 3 + 2]

        kwargs = { 'x0': x0, 'y0': y0, 'z0': z0, 'x1': x1, 'y1': y1, 'z1': z1 }
        return kwargs

    def get_n_faces (self):
        return len (self._object_data['fce_data']) // 4

    def get_face (self, n_face):
        x0 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 0] * 3 + 0]
        y0 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 0] * 3 + 1]
        z0 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 0] * 3 + 2]

        x1 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 1] * 3 + 0]
        y1 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 1] * 3 + 1]
        z1 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 1] * 3 + 2]

        x2 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 2] * 3 + 0]
        y2 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 2] * 3 + 1]
        z2 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 2] * 3 + 2]

        x3 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 3] * 3 + 0]
        y3 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 3] * 3 + 1]
        z3 = self._object_data['vtx_data'][self._object_data['fce_data'][n_face * 4 + 3] * 3 + 2]

        kwargs = { 'x0': x0, 'y0': y0, 'z0': z0,
                   'x1': x1, 'y1': y1, 'z1': z1,
                   'x2': x2, 'y2': y2, 'z2': z2,
                   'x3': x3, 'y3': y3, 'z3': z3 }
        return kwargs

    def get_n_centers (self):
        return len (self._object_data['cnt_data']) // 3

    def get_center (self, n_cnt):
        x = self._object_data['cnt_data'][n_cnt * 3 + 0]
        y = self._object_data['cnt_data'][n_cnt * 3 + 1]
        z = self._object_data['cnt_data'][n_cnt * 3 + 2]
        return { 'x': x, 'y': y, 'z': z }

    def get_n_normals (self):
        return len (self._object_data['nml_data']) // 3

    def get_normal (self, n_nml):
        x = self._object_data['nml_data'][n_nml * 3 + 0]
        y = self._object_data['nml_data'][n_nml * 3 + 1]
        z = self._object_data['nml_data'][n_nml * 3 + 2]
        return { 'x': x, 'y': y, 'z': z }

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

import gi
gi.require_version ('Gtk', '3.0')
from gi.repository import Gtk, Gio
from Globals import Environment

class UI ():
    def __init__(self):
        pass

    def register_res (self, path_to_res):
        res = Gio.resource_load (path_to_res)
        Gio.resources_register (res)
        return res

    def register_ui (self, path_to_ui):
        return Gtk.Builder.new_from_resource (path_to_ui)

    def get_obj (self, objname):
        return self.get_object (objname)

    def unregister_res (self, res):
        Gio.resources_unregister (res)

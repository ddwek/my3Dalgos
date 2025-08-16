my3Dalgos
=========

my3Dalgos is a demonstration program and a future rich-featured and powerful
3D object editor. It's primarily intended to be a simple and lightweight
library written in Python, with the chance to be ported to other programming
languages such as C or C++ for speed gaining due to the nature of compiled
software which just require one, and just one, interpreter to run on your OS.

Besides the running load, it is mainly designed to be easy to read, study and
modify it for people with some knowledges in Python, one of the most popular
and cutting-edge languages nowadays.

As we said sooner, it's considered temporarily as a "demo" since when you
run it you'll only see a cube, which can be translated, zoomed-in and out and
rotated in its three axis (X, Y, Z). See the "match/case" blocks of code at
key_press_cb() of "src/MainBuilder.py" to know which keys let you move the
object in the sense and direction that you want.

Requirements
============

For simplicity of things, this cube has only 8 vertices, 12 edges and 6 faces.
More sophisticated objects can be added if you're using it as a map where
the eyes of the character you are creating are moving according the POV
(short for Point Of View, as you may know). It means that it can be run on
slow, old machines for trying this software.

The demo was built by using different APIs such as GTK+, Gio, GObject, GDK,
Cairo and the like. Please note that I'm not using libSDL or Pygame (which in
turn uses SDL).

Last but not least, I'm not writing it to be OpenGL compatible, not now. Of
course, if you want to seize the hardware acceleration capabilities of your
system, you should consider using OpenGL or similar stuff designed to run
SIMD with integers, floats, doubles, etc. But, in the meantime, you can use
my algorithms to render R^3 objects to R^2 figures.

Installing
==========

We're not using either setuptools or autotools to run the demo by now. That
means that you just need to download the xzipped tarball or cloning the repo,
unpacking it and change to "./data" subdirectory to manually execute
"glib-compile-resources ui.xml". You will generate ui.gresource that is the
binary bundle of the UI elements. Then you can chdir to the "./src" and
type "./main.py" on your terminal. That's it.

Hope you enjoy ;-)

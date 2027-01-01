# The window

`dxcad gui` opens the viewer: an OpenCASCADE scene on the left, the model.py
in a pane on the right, and the output of the last run under it. Everything
the window does to a document is an edit that can be undone, and everything it
builds it builds through the same kernel the command line uses.

The window is the one part of DX-CAD&trade; that needs a display. Every other command
runs on a machine with none.

## Opening it

On nothing, on a project, or on a model.py. These three are the whole of it:

```
dxcad examples bracket
dxcad run bracket.py --output bracket.dxcprt
dxcad gui
dxcad gui bracket.dxcprt
dxcad gui bracket.py
```

`dxcad-gui` opens the same window with no console behind it, which is what a
desktop shortcut points at. Every command here is in [cli.md](cli.md).

A file that cannot be opened is never met with silence (item 803). Started on
one, by any of these names or by a double click in Explorer, DX-CAD brings its
window up with nothing open and a box that names the file, why it cannot be
opened (it does not exist; it is not a DX-CAD project; for a STEP file that
does not read, the STEP reader's own error) and what would work. The same
words go to the log and the output pane, and the exit status is 2 once the
window is shut. A STEP file is not opened as a project: `dxcad import` makes
a project of it, and a model's import_step reads it. With a window already
open, that window says it instead, once. If DX-CAD cannot start at all, a
message box of the system's own says why in one line and where the log is.

When anything keeps the window busy for a second, a large drawing being
drawn, a model being built, an add-on's command, a small "Please wait" window
appears over it with what is being done, and stays a second after the work
ends so it never blinks away; a command that takes under a second never shows
it. While a model builds it has a Cancel button, which ends the run with
the document as it was, as Stop on the status bar and Esc do. A command with
a bar of its own (Export 3D PDF..., Export 3D Web Page..., Animate...) shows
that bar alone, so one dialog is on screen at a time. "Please wait" stands
over DX-CAD's window only: on Windows, when another application comes to the
front it goes too, and comes back without taking the focus when DX-CAD does;
on Linux it is DX-CAD's window's own; on macOS, where another program's window
cannot be, it stays over every window while it is up.

Opening a file says so sooner: when it takes over half a second, from File >
Open, Open Recent, a double-click in Explorer or an assistant alike, "Please
wait" reads "Opening NAME, please wait..." with a moving bar and the step under
way (Reading the file, Building the parts, Drawing), and goes once the model
shows (item 1232). A file opened as DX-CAD starts shows the start screen instead.

A message too long for the status bar is cut with "...", and its whole text
is kept: it is the bar's tooltip, and a click on the bar opens it in full in
a small box with Copy and Close, so the end of a long refusal, what to do
about it, is never lost. A message that fits has neither.

Work that knows its steps says how far it has got: drawing a sheet's views
(view n of N) and exporting a drawing, each of its sheets' views a step. It
shows a bar with the percent done and, once at least 5 percent is done and 5
seconds have passed, the time left ("About 3 minutes left": whole minutes
above a minute, tens of seconds below). Work whose steps are not known, such
as a model build, shows a moving bar and the time so far ("2 min 10 s so
far"), never a made-up percent. An export can be cancelled too: Cancel stops
it at its next view, no file is written, nothing is changed, and the status
bar says "Cancelled: nothing was changed". Work that cannot stop shows no
Cancel. The window stays the size it is whatever it says.

## Tabs

Several documents can be open at once, one tab each (item 570). Each tab has
its own parts, model pane, undo history and file name, and the Parts and
History docks, the title bar and the actions follow the tab in front. The
tabs show above the view once there are two; drag one to move it, and
`Ctrl+Tab` and `Ctrl+Shift+Tab` step through them. The button at the
tabs' right, or Window > Tile, shows them side by side instead. Closing the window asks
once for each tab with unsaved changes. With a window open, `dxcad gui FILE`
or a double click on a part, assembly or drawing file hands the file to that window as a tab. An
agent over `dxcad serve --window` works on the tab in front, and each result
names it.

## The menus

One section per menu, in the order the menu bar has them, and one row per
action. A shortcut is written as Qt writes it, so `Ctrl+Shift+S` on Windows
and Linux is Cmd+Shift+S on a Mac; an action with no shortcut has an empty
cell. The test suite reads the menu bar offscreen and holds this list to it,
row for row.

The menus and toolbars follow the tab in front (item 856). A command that
does not apply to it is greyed, not hidden, so the menus keep their shape,
and the pointer over it says why: a Model or Sheet Metal command on a
drawing's tab says "Open a part or assembly for Flange", a Drawing command
on a part's says "Needs a drawing tab: open a drawing for Add View", and a
Sketch tool with no sketch in progress "Start a sketch for Line". Files,
Undo, Redo, Delete, Zoom Window, Measure, the panels, the window and Help
apply on every tab. A command that applies but is greyed for want of
something says what it needs, such as "Fuse: Needs two parts or more". An
add-on's command is greyed the same way where it says it does not apply.

### File

| Action | Shortcut | What it does |
| --- | --- | --- |
| `New Part` | `Ctrl+N` | An empty part in a new tab, with the model pane holding the template a new model starts from. A tab with nothing open is started again instead. It is saved as a part file, `.dxcprt`. |
| `New Assembly` | | An empty assembly in a new tab, saved as an assembly file, `.dxcasm`: the model pane shows how parts are used from their own files with `use()` and placed with `place()`, and the Parts dock opens. |
| `New Drawing` | | A drawing of the saved part or assembly in front, on the default sheet, in a tab of its own, saved as a drawing file, `.dxcdrg`; as `Drawing...` does at its default size. |
| `Open...` | `Ctrl+O` | Open a part, assembly or drawing file (.dxcprt, .dxcasm or .dxcdrg; an older .dxcad or .dxcaddrg opens as one of them) in a tab of its own; a file already open brings its tab forward. Nothing in it is run: a carried model is asked about at the first Run, unless it was trusted before with Trust This Project's Model. |
| `Open Recent` | | The last 15 files opened or saved, newest first, fifteen rows without scrolling, each as its name, its folder and when it was last opened or saved ("today 14:02", "yesterday" or the date), its full path as a tooltip, the first ten numbered 1 to 9 and 0 for the keyboard; kept from one session to the next. Opening or saving a file moves it to the top. A file that is gone is greyed and in italics, marked (not found), and cannot be chosen; Clear Missing takes every such file off the list, and Clear Recent empties it, leaving a greyed No recent files. A file opens in a tab, as Open's does. |
| `Close` | | Close the current tab, as its cross does; the last tab is put back as New leaves it: no parts, no model, no name, and any sketch ended. Unsaved changes are asked about first. Greyed while nothing is open. |
| `Save` | `Ctrl+S` | Write the document, and the pane's model with it, back where it came from; in a drawing's tab, the drawing as a .dxcdrg. A file opened as an older .dxcad or .dxcaddrg is saved in its new type beside it, the old file kept. |
| `Save As...` | `Ctrl+Shift+S` | Write the document to another file, which becomes the window's own. |
| `Save Model` | `Ctrl+Shift+M` | Write the pane's text back to the model.py it was opened from, and nothing else. |
| `Save a Copy for Older DX-CAD...` | | On a part's or an assembly's tab: write a copy that DX-CAD 0.1.10 and earlier open (item 1511). DX-CAD 0.1.11 saves parts and assemblies at schema 4, each part as OCCT's binary BREP, which opens a big assembly in half the time but which older DX-CAD refuses; the copy is schema 3, text BREP. A box asks where, offering NAME-for-older-dxcad beside the file, its path box with a "..." opening the save dialog for the file's kind; a name not ending as a DX-CAD file gains its kind's suffix. The file you are working on stays the window's own, saved or not as it was, and the copy may not be written over it. Not on a drawing's tab. |
| `Convert Shop Records...` | | Make a drawing's records of the shop plugin (`dxcad_shop`, which drew the AC10R set) DX-CAD's own, in a new file (item 1534). The open dialog asks for the drawing, the one in front to begin with, and the save dialog for the new file, NAME-converted beside it; the drawing chosen is not changed, and opening a drawing never converts anything. Its texts (shop.text) and notes (shop.notes) become notes blocks, its tables (shop.table) tables and its dimensions between two model points on a standard view (shop.dim) DX-CAD's own dimensions, each drawn where the plugin drew it; a notes block wraps by the font's own widths, so a line may break at another word. Every other record stays the plugin's, drawn from its last drawing as before, and so does one an annotation names, a crop clips or whose last drawing overlaps another's. A box then says how many of each kind were converted, which were kept and why, and names each line of the model that calls shop_note, which keeps needing the plugin. A drawing with no record of the shop plugin writes no file: the box and the status bar say "This file is created using your current version of DX-CAD. Conversion of shop records not required" (item 2017). Also `dxcad drawing --convert-shop IN.dxcdrg --output OUT.dxcdrg`. |
| `Version History...` | | The model's versions, newest first: each save, each run after an edit and each change the Assistant makes keeps one in the project, with its time, who made it (you, or the Assistant with the first line of what it was asked) and one line saying what changed; the last 200, the oldest let go first. A chosen version is compared with the pane as text, the lines taken out and put in. Restore builds it, one undo step, and keeps it as a new version; Save as .py... writes it to a file. No key or token is kept in a version. |
| `Export Model...` | | Write the pane's text to a new .py file, which the window then follows. |
| `Import Model...` | | Read a model.py into the pane, leaving the document as it is until the next Run. |
| `Import...` | | Bring a STEP file or a DXF drawing in through [the Import wizard](#the-import-wizard): the file, its format read from what it holds; a check of what it holds before anything is added; how it is placed; a summary, and Finish writes it into the model, one step for Undo. After a DXF the window works in 2D drafting, and after a STEP in 3D modelling; File > Settings... > Mode switches back. A DWG is refused: save it as DXF from the program that made it. |
| `Wall from Photo...` | | One photo of one flat wall squared up at true scale (see [The Wall from Photo box](#the-wall-from-photo-box)): pick a JPEG or PNG, click four points on it that are the corners of a rectangle you measured on the wall, in any order, and type its width and height; Square Up draws the photo square at true scale in a view you pan and zoom. Click two more points and type their measured distance, and the box says the difference in mm and percent: the result's accuracy. The lens is corrected from the photo's own values (LensK1, LensK2, LensFocalPx in its text or XMP) or values you type, and otherwise not at all, which the box says. Keep with Project writes the squared photo and its scale beside the saved project, in a folder named after it with ` wall` on the end, for the next part to trace over. Nothing is found, snapped or corrected for you: every point is where you clicked (item 1275). |
| `Insert Scan...` | | Link a laser scan to the project as a reference, in [the Insert Scan box](#the-insert-scan-box) (item 1393): a PLY (ASCII or binary), PTS or XYZ text file picked with its "..." button, the units its numbers are in, and where it goes, typed: the site's survey point (easting, northing and elevation, in the scan's units) taken off every point, a turn about the vertical axis and an offset in mm. The file is read once to check it and stays where it is: the project keeps a link to it with its placement, the count of points shown, its clip box and slices, never its points, and no export writes them. A project whose scan file has gone says so when it opens and keeps the scan. One undo step. Nothing is fitted, found or snapped to. See [Scans](scans.md). |
| `Remove Scan...` | | Take a scan out of the project, the one there is or the one you pick (item 1393); its file is left as it is. One undo step. |
| `Scan Clip Box...` | | Clip a scan to a box whose corners you type in mm, in [the scan clip box and slice box](#the-scan-clip-box-and-slice-box) (item 1394): only its points inside the box are drawn and sliced. The box starts at the scan's own clip box, else at its points' extent; untick Clip to the box to show every point again. One undo step. |
| `Scan Horizontal Slice...` | | Slice a scan across at a height and thickness you type, in mm (item 1394): the points within the thickness, centred on the height, are drawn in a colour of their own over the scan's grey, to trace over with the ordinary tools. One undo step. |
| `Scan Vertical Slice...` | | Slice a scan upright along a line whose two ends you type, (x, y) in mm, and a thickness (item 1394): the points within the thickness of the upright plane through the line, and between its ends, are drawn in a colour of their own. One undo step. |
| `Draw Scan Vertical Slice` | | Draw a vertical slice's line instead of typing it (item 1394): the next two left clicks in the 3D view are its ends, where each click meets the ground plane (z = 0); then the slice box opens with those ends, to type its thickness. Nothing is snapped to: each end is where you clicked. Choose it again while it waits to stop. |
| `Export Drawing...` | | In a drawing's tab, write its sheet as a PDF or a DXF, as `dxcad drawing` does. Otherwise write the sketch being drawn, or else every Sketch the model names, as a DXF or an SVG drawing by the extension given, in millimetres, one layer or group per sketch: lines, arcs, circles, ellipses and splines each written as themselves. |
| `Export Parts...` | | Write the picked parts, or every part when none is picked, to one STEP, STL, 3MF, BREP or glTF binary (.glb) file, by the filter chosen or the name's ending, as `dxcad export` writes them; a 3MF keeps each part a named object, and a .glb each part a named node in its colour and place, meshed as the 3D view meshes it, for web pages and other 3D tools. Greyed with no part, hidden in 2D drafting. |
| `Export OBJ...` | | Write the picked parts, or every part when none is picked, as a Wavefront OBJ: asks the mesh tolerance in mm (0.01 to begin with, as 3MF's; a smaller one makes more triangles), then where. Each part is an object named after it, meshed as 3MF meshes it, in its place, in millimetres (said in the file's first lines), with vertex normals, sharp where two faces meet; its colour goes in a material of its own in the .mtl of the same name written beside the .obj, the 3D view's part colour for a part with none. `dxcad export PROJECT NAME.obj` (or `--obj`, with `--tolerance`) writes the same files. Nothing in the model changes (item 1573). Hidden in 2D drafting. |
| `Drawing...` | | Make a drawing of the saved project in a tab of its own, on a sheet asked for, A4 to A0, A4-portrait or one of the ten ISO and ANSI sheets, as `dxcad drawing` draws one: the front, top, right and isometric views with hidden edges dashed, packed by their drawn sizes beside the parts list at the largest standard scale they fit at, a thin view taking only its own room (item 1650; the scale and the views' places are kept with the drawing, and a new sheet size lays them out again until a view is moved or a scale set), in the title block with the project, file, date, scale and sheet size filled in, and the bill of materials as a parts list. Each hole a view sees round may have its centre lines: Centre marks in Drawing properties, off on a new drawing unless the model calls `centre_marks(True)`. The drawing is a document of its own: drag a view to move it, the view and its sizes and label following the pointer while it moves, one undo entry when it is let go and Esc putting it back mid-drag; the top and right views stay in line with the front, moving with it, the top only up and down and the right only sideways, unless Unlock Alignment (on the view's right-click menu, or In line with the front view in Drawing properties) lets one move freely, Lock Alignment putting it back in line; right-click a view to show or hide its dashed hidden lines, and right-click the sheet for its scale (Drawing Scale... offers the standard scales largest first, 1:20, 1:50, 1:100, and takes one typed, 1:25, answering in words what is not a scale, item 1655), its title block fields, whether the dimensions and the parts list are shown and (item 1467's explode steps) Exploded Isometric, which draws the isometric view with each part where the model's `explode_step` lines put it and a thin phantom trail line from each moved part's home to its place (on a TRAILS layer in the DXF; the label says ISOMETRIC (EXPLODED), and the other views and sizes stay assembled), each one undo entry. While a drawing's tab is in front, the left dock shows Drawing properties: the sheet's size, its Title Block... and the parts list's columns, ticked and dragged into order (Item, Part number, Description, Material, Qty and Rev by default, Size and Mass to be had; the description and material are a part's own description and material properties when it has them), remembered for new drawings and for the bill's Save CSV..., and for the view clicked on the sheet its label and hidden lines. The scale is two number fields, 1 : N or N : 1 with any positive numbers (1 : 25, 1 : 7.5, 2 : 1), the standard ratios offered beside them and To fit as a button; it is applied as it is typed, after a short pause and without Enter, the title block following, and a field that is not a number above 0 is marked red and changes nothing. With a view clicked, the scale typed is that view's own: it alone is drawn at it, with its centre lines and hole callouts, its label says it ("TOP SCALE 1 : 10"), and the title block keeps the sheet's; To fit gives it the sheet's scale again. Save writes it as a .dxcdrg, which holds the project's path and no geometry, so the sheet is drawn again from the project whenever the drawing is opened or its tab comes forward, and the status bar says so; a project that is gone is named by its path. Export Drawing writes it as a PDF or DXF. A project not yet saved is asked to be saved first. Greyed with no part, hidden in 2D drafting. |
| `Export 3D Web Page...` | | The parts as one .html file that anyone can open in a browser or on a phone, with no CAD, no plugin and no internet: they turn, pan and zoom the model, pick a named view (the view on screen when you exported it first, then Front, Top, Right and Isometric), show or hide each part in its list, and measure between two corners in mm ([3D web pages](3d-web-page.md)). The page is made at each fineness first under a bar with Cancel, so the question that follows, Normal (as the 3D view), Coarse or Fine, gives the size of the file each makes; then name the file. It is written beside its name and renamed when complete; Cancel at any step leaves no file. Nothing in the model changes. `dxcad export-web` writes the same page from the command line. Greyed with no part, hidden in 2D drafting. |
| `Export 3D PDF...` | | The parts as a PDF with one landscape page, A4, A3 or Letter, whose model turns, pans, zooms and measures in Adobe Acrobat Reader once the reader clicks Trust this document, each part named in its model tree, with named views: the view on screen when you exported it, the default, then Front, Top, Right and Isometric ([3D PDF](3d-pdf.md)). Readers with no 3D, browsers among them, show a picture of the default view instead; a line under the model names the project, DX-CAD's version and the date, and says lengths are in mm. Pick the paper, name the file, and the PDF is made under a bar with Cancel; it is written beside its name and renamed when complete, and Cancel at any step leaves no file. Nothing in the model changes. `dxcad export-3dpdf` writes the same kind of file from the command line. Greyed with no part, hidden in 2D drafting. |
| `Export for Render...` | | The model handed to Blender for rendering: name a .glb, and beside it are written the .glb, holding every part in its place in its finish or colour (each finish with its texture and normal map), the lamps and a glowing part's light, the sun and the camera, and NAME_blender.py, a script that sets Blender's Cycles with the samples, denoiser, sky or .hdr, exposure and size the Render box was last given and renders NAME.png ([Rendering in Blender](render.md#rendering-in-blender)). Run it with `blender --background --python NAME_blender.py`. Nothing in the model changes. On the File menu, not on its toolbar. Greyed with no part, hidden in 2D drafting. |
| `Render Set in Blender...` | | The project's render set in a table, a row a picture: its camera (a named camera or a standard view), sky (studio, a time of day, or the sun at a time and date at the project's site), exposure, quality, size, lamps on or off and name, with Add Row and Remove Row, the folder, Blender's program and Render every row again. Render keeps the rows in the project file as one undo step and renders every row in Blender in one go, a program apart, while the window stays free: a bar per row, and Cancel stops Blender. Each picture is CAMERA-PRESET.png, a row rendered before from the same model and settings is skipped, a row that fails is said and the rest go on, and index.html in the folder is a contact sheet ([Render sets](render.md#render-sets)). On the File menu, not on its toolbar. Greyed with no part, hidden in 2D drafting. |
| `Render Pack...` | | The project's render pack: one recipe crossed into pictures. Tick the cameras (none: every named camera), lenses, heights (eye, raised, drone), times of day, dates, clear or hazy skies, .hdr pictures, exposures, depth of field and lamps; the limit the crossing is thinned to evenly and the pictures struck out; each stage's size, the folder and Blender's program. Render drafts renders every picture at draft quality in Blender in one go, a program apart, while the window stays free, with a contact sheet in FOLDER/draft grouped by camera and by light, each picture with a tick box; Render ticked at final renders only the drafts ticked in the box's list at final quality and size into FOLDER/final. The recipe is kept in the project file as one undo step ([Render packs](render.md#render-packs)). On the File menu, not on its toolbar. Greyed with no part, hidden in 2D drafting. |
| `Send to Slicer` | | Write the picked entry, or every entry when none is picked, to a 3MF and open it in the slicer, which is asked for once and remembered. |
| `Where Used...` | | On a saved file: the assemblies and drawings in a folder chosen, and every folder below it, that use this file, each with how many copies it holds, as `dxcad where-used` lists them. Every part keeps a stable id through renames, so an assembly that uses a part by its old name still finds it, saying the new name in the model's output. |
| `Title Block...` | | The fields a person fills in once for every drawing: company, drawn by, checked by, material, finish, general tolerance, drawing number and revision, and since item 974 every other text a title block shows, the title, scale, date and the others the sheet fills itself among them, each left blank to stay automatic; and the font the drawing is lettered in, the bundled DejaVuSans (the default) or any TrueType font the system has, with the height of its dimensions, labels and fields, 2.5, 3.5, 5 or 7 mm. Kept from one session to the next and used by every sheet File > Drawing makes. |
| `Sheet Setup...` | | With a drawing tab in front: the sheet in front's size, orientation and title block in one box (see [The Sheet Setup box](#the-sheet-setup-box)). Any size may be landscape or portrait, and a sheet may take DX-CAD's default title block, ISO 7200's or ANSI's drawn at its own size, or a DXF template of your own, kept with the drawing relative to its folder so it is found when the folder moves. Each sheet of a drawing keeps its own, so an A1 general arrangement and A3 portrait detail sheets live in one file; OK is one undo step (item 1521). Greyed with no drawing in front. |
| `Trust This Project's Model` | | Trust the model the project in front carried, so it runs here with no question. Kept in the settings by the project's path and the SHA-256 of the model's text, never the text: opening the same file with the same model is trusted again, and any other model at that path is asked about. Answering Trust and run at the question does the same; a trusted project saved keeps its trust for the text saved. The model pane's header says whether a carried model is trusted. Greyed unless the model in front came in a file and is not trusted. |
| `Revoke Trust in This Project's Model` | | Forget that trust: the model is asked about again before it runs. Greyed unless the model in front is trusted. |
| `Settings...` | | Settings, in groups. Mode, the first, is 2D drafting or 3D modelling, 3D modelling at the start: 2D drafting hides every action that acts on a solid (Extrude, Revolve, Edit > Mirror's part option, Sketch on Face, the printability actions and Send to Slicer) and names itself in the title, and 3D modelling shows everything. The mode changes the window only, not the kernel, the command line or the agent door, and is remembered between runs. View, the second, holds Show Planes and After a run (item 964): Keep the Camera, Fit the Model (the default) or Follow New Parts, the parts new or changed since the last run (all of them the first time), with Fill, from 0.5 to 1.2 and 1.0 at first, the share of the view's tighter side the parts fill; every fit after a run follows it, F5, Run on Change, the window's build commands, the end of an Assistant turn and the fit after an agent's quiet spell, while a model opened on its own keeps its first framing, and Keep the Camera leaves the view as it is and does not turn it; Runs (item 977), the seconds a run of the model is given before it is stopped, 60 at first and from 5 to 3600, which an agent's run in the window and a drawing export's run are held to as well, Model > No Time Limit setting it aside, and Let Claude run models from Claude Desktop (item 988), the answer to the question Connect Claude Desktop asks once, which writes this copy's link again to match, and Show a notice when Claude Desktop connects or disconnects (item 1233), on at first: the notice stands in the window's bottom right corner for six seconds, and a line on the status bar that stays says "Claude Desktop connected" or "disconnected" either way; Recovery, the minutes between keeps of the unsaved tabs; Parts, the Default material: what a part with no material of its own is made of, mild steel as shipped, which the Parts dock and the Bill of Materials mark "(default)" (a sheet part is its spec's metal); Updates, Check for updates at start, on as shipped (Help > Check for Updates). On macOS it is under the application menu. Controls (item 686) is DX-CAD's own, Classic CAD controls (middle-button orbit) or Touchpad (item 1563, as View > Controls has them): under the second the middle button rotates, Ctrl+middle pans and Shift+middle and the wheel zoom, the left button only picks, `Ctrl+1` to `Ctrl+7` are Front, Back, Left, Right, Top, Bottom and Iso, `Ctrl+8` Normal To, and in the 3D view `F` fits, `Space` shows the View Selector and `S` the Shortcut Bar. The first start asks "Used to another CAD program?" once. Under the presets, Zoom about the cursor is View > Zoom About the Cursor (item 963). Under either preset the arrow keys pan the 3D view while it has the focus, a tenth of the view a press and a hundredth with Shift, and not while the script pane or another field has it. |
| `Quit` | | Close the window, asking first when there is an unsaved edit. |

### Edit

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Undo` | `Ctrl+Z` | Take back the last edit to the document, the model pane following it. The button says in words what it takes back, named for the command that made it: "Undo Run Script", "Undo parameter WIDTH", an add-on's "Undo Frame Check", "Undo remove Post 1", and "Undo script change" where no command is known (item 2088). |
| `Redo` | `Ctrl+Y` | Put back the last edit that was undone, named in the same words as Undo named it. |
| `Rename...` | | Give the picked entry another name, which the model is rewritten to match. A part made in a loop or a helper is renamed by a `rename()` statement after the parts. |
| `Duplicate` | | A copy of the picked entry, under a name of its own, set its own width along x and left picked. |
| `Move...` | | Move the picked part by dragging it in the view: after Move, press and drag, and the part follows the pointer in the plane of the screen, drawn where it would go with how far beside the pointer; let go and it is put there, one undo step, its line in the model wrapped in `translate`. Hold `X`, `Y` or `Z` to keep the drag to that axis of the model; press it and let go, with no drag between, and the axis is kept until another of the three, or the same one again, is pressed, the status bar saying which. Type a number for the distance instead, along the axis kept or the way the drag is going, or with its axis (`x 112`, `112 x`, `z -9`), or three numbers `dx, dy, dz` for a move by that vector, and `Enter` puts the part there. `Esc` leaves it where it was. A part held by mates moves only along what they leave it free to do, on its face or along its axis; where they leave nothing it does not move, and the status bar names the mate that holds it. |
| `Move by Distances...` | | Move the picked part by X, Y and Z typed in mm, in [the Move by Distances box](#the-move-by-distances-box): OK moves it once, one undo step, its line in the model wrapped in `translate` as Move writes it. For anyone who cannot hold X, Y or Z while typing, or drives DX-CAD from elsewhere. |
| `Rotate...` | | Turn the picked parts, or a picked sub-assembly as one, about an axis by an angle typed, in [the Rotate box](#the-rotate-box): X, Y or Z of the model, a picked straight edge or cylinder's axis, or a picked planar face's normal, through the picked parts' centre, the origin or a point typed. OK turns them together, one undo step: each part's line in the model wrapped in `rotate`, a placed part's or sub-assembly's `place` given its new `at=` and `rotate=`, so a part used from its own file turns where it is placed. A part held by mates turns only about what they leave free; otherwise it is refused and the status bar names the mate. A sheet part is not turned. |
| `Mirror...` | | Add the picked entry mirrored in the XY, XZ or YZ plane, or in the picked face when one planar face is picked, as a part of its own after the original, writing `mirror` into the model. |
| `Delete` | `Del` | Take the picked entries out of the document. |
| `Select Category...` | | Pick every element whose type is in one category, chosen from the categories the model's elements are in (`element_type` and `values_of`, item 1145). Greyed when no element has a type. |
| `Copy Picture` | `Ctrl+Shift+C` | Put what the tab in front shows on the clipboard as a picture, at the view's size in pixels: a part's or an assembly's 3D view as it stands, through its own camera, or a drawing's sheet in front as the window draws it. The status bar says its size, "Copied a picture, 1920 x 1080". Nothing is written to disk and nothing in the model or the drawing changes, so there is no undo step. Greyed on the start page. |
| `Copy Picture at...` | | Copy Picture at a width you type, 320 to 4096 pixels (1920 to start with), the height following the view's proportions. A width outside those is refused in words and the clipboard is left as it was. Greyed on the start page. |
| `Go to Line...` | `Ctrl+G` | Put the caret in the model pane on a line, given as `120`, or on a line and column, `120:5`, each counted from 1, the line centred. A line past the end goes to the last line; anything else says what it takes. |
| `Find...` | `Ctrl+F` | Open the Find bar under the model pane, holding the words selected in it: every match highlighted and "n of m" said, with Match Case, Whole Word and Regular Expression. Enter or `F3` finds the next match, Shift+Enter or `Shift+F3` the previous, wrapping round the end and saying so; an expression that is not one is named in the bar. Escape closes it and takes the highlights away. |
| `Find Next` | `F3` | The next match of the Find bar's words after the caret, wrapping round. |
| `Find Previous` | `Shift+F3` | The match before the caret, wrapping round. |
| `Replace...` | `Ctrl+H` | The Find bar with a Replace field: Replace (or Enter in the field) changes the match the caret is on and finds the next; Replace All changes every match as one step, one Undo taking it all back, and says how many. Match Case and Whole Word are honoured, and with Regular Expression `\1` and `\g<name>` in the replacement are the match's groups. |

### Select

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Save Selection As...` | | Keep the selected parts under a name typed, as a named selection set (item 1575), one undo step; a set of that name is replaced. The set is kept in the project file, never in model.py, and a rebuild leaves it as it is. With nothing selected the status bar says to select the parts first. Greyed with no part. |
| `Selection Sets...` | | The project's selection sets in a list, each with how many parts it names ([The Selection Sets box](#the-selection-sets-box)): Select, or a double-click, selects the parts of the set the model still makes and says on the status bar how many it no longer does; Rename gives it the name typed beside it and Delete takes it away, each one undo step. An assistant's select_set does the same as Select. |

### View

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Fit` | | Frame everything the document holds. |
| `Zoom About the Cursor` | | Off at first. While ticked the wheel zooms about the point under the cursor, the part there or the point on the plane the view turns about, which stays where it is on screen; unticked it zooms about the middle of the view. Also in Settings, under Controls. Kept for the next start. |
| `Fit Selection` | `Shift+F` | Frame the parts selected in the 3D view, keeping the view direction: they fill the view's tighter side to 1 / 1.15, centred. With nothing selected it frames every part shown. Also on the view's right-click menu. |
| `Zoom Window` | `W` | Drag a rectangle in the 3D view and it zooms to fit it, keeping the orientation: the rectangle is fitted at the depth of the nearest part under its centre (or of the parts' middle when nothing is there), its larger side filling the view; on a drawing's sheet the sheet does the same. Esc lets the rectangle go, and a click without a drag does nothing. Also on the View toolbar. |
| `Measure` | | Measure by picking, in the 3D view, in a sketch being drawn (its own lines can be picked) and on a drawing's sheet, where a view's scale gives the model's sizes. It stays on until Esc. One pick: an edge's length; a circle's or an arc's radius and diameter; a face's area, and for a face of a part in the 3D view the part's volume and its mass in its material (item 1347); a point's place. Two picks: the least distance between them with its dX, dY and dZ, the distance between their centres where both are circles or arcs, and the angle between two straight edges or flat faces. A third click starts again. A pick snaps to a vertex, the middle of an edge or the centre of a circle or an arc of what is under the pointer, with a marker there before the click. The status bar says what to pick ("Measure: pick a point, edge or face - Esc to finish") and then each measurement on a line ("Distance 60.000 mm  dX 60.000  dY 0  dZ 0"). The measurement is said by the picks and in the Measure panel, which opens on the left as a tab over the parts' properties and shuts when Measure ends; its Copy puts it on the clipboard. Sizes are in millimetres, to three decimals or a drawing's own. The button stays pressed while Measure is on, and pressing it again ends it. Nothing is added to the model, and no tolerance is checked. Also on the View toolbar. |
| `Fit Sheet` | | On a drawing tab, show the whole sheet again. The sheet also zooms at the cursor with the wheel and pans with a middle drag, and keeps its zoom when it is drawn again. |
| `Front` | | Look along +Y. |
| `Back` | | Look along -Y. |
| `Left` | | Look along +X. |
| `Right` | | Look along -X. |
| `Top` | | Look down from +Z. |
| `Bottom` | | Look up from -Z. |
| `Iso` | | The three-quarter view a part is usually drawn in. |
| `Normal To` | | Look square at the picked planar face, from the side it faces; with none picked the status bar says to pick one. `Ctrl+8` under the classic CAD controls. |
| `View Selector` | | A pop-up of the seven views and Normal To at the cursor; `Space` in the 3D view under the classic CAD controls. |
| `Shortcut Bar` | | A pop-up at the cursor of the eight commands used most this session, most first, made up from Save, Undo, Redo, Fit, Iso, Run Script, Mate and Duplicate; `S` in the 3D view under the classic CAD controls. |
| `Show Planes` | | Show or hide the three principal planes, XY, XZ and YZ: large, very faint squares about the origin, each tinted as the triad axis that stands out of it, the plane being sketched on a little stronger. Each fades as the view turns it edge on, over about a fifth of a second, and is not drawn at all edge on. Hidden, the plane a sketch is open on still shows. Also on the view's right-click menu and in File > Settings; remembered between runs, on at the first. |
| `Wall Photo` | | Tick to lay the saved project's squared wall photo, the one File > Wall from Photo... kept in the folder beside it, on the XY plane at its true scale and place, under everything, to trace over with the Sketch tools (item 1282): its corners where `wall.json` puts them, a pixel `1 / pixels_per_mm` mm across. It is never picked and nothing snaps to it; the sketch's snaps act on what is drawn, never on the photo. Untick to take it down. With no saved project or no squared photo it says so and stays off. Not on the View toolbar. How the photo looks is a manual check. |
| `Constraint Symbols` | | Show or hide the symbols drawn beside a sketch's constraints (item 1333). Shown, a click on one picks that constraint and Delete removes it; hidden, none is drawn or picked. In every tab alike; on at the start of each session. |
| `Fasteners and Lifting Points` | | Show or hide a marker for each fastener and lifting point the model writes (item 1358): a line along its axis, towards a fastener's head, with its id; green for a fastener, red for a lifting point. Never picked. Each tab shows its own model's; off at the start of each session. See [Fasteners and lifting points](manufacturing.md). |
| `Explode...` | | Draw the parts moved apart for an exploded view: each away from the assembly's centre of mass by the factor asked times its distance from it, 0 being assembled. Only the drawing moves; picking, measuring and every edit act on the real parts, and a click on a part as it is drawn picks it. Hidden in 2D drafting. |
| `Hide` | `H` | Hide the picked parts: they are not drawn and a click goes through them. Their rows in the Parts dock stay, greyed, with their eye unticked; the eye ticks or unticks one part, and the dock's right-click menu has Hide or Show for the part under it, Hide Others and Show All. Also on the view's right-click menu. Hiding is a view's state: nothing is written into the model, no undo step is made, and the file keeps the parts hidden. |
| `Show` | | Show the picked hidden parts again, a part picked from its greyed row in the Parts dock. |
| `Hide Others` | | Hide every part but the picked ones. Also on the view's right-click menu. |
| `Show All` | `Shift+H` | Show every hidden part again. Also on the view's and the Parts dock's right-click menus. |
| `Section View` | | Cut the view with a plane, XY, XZ or YZ through the parts' middle or a picked face's plane, also on the Display toolbar: the side beyond the plane is not drawn and the cut faces are capped, hatched in each part's colour. Picking and measuring work on the cut view. Only the view changes, never the model; Esc or Section View again ends it. While it is on, a banner across the top of the view says so, with Turn off, and the cutting plane is drawn faintly; hidden parts and an exploded view are said the same way. The section is the document's: it stays with its file, a new file and an example start without one, and a file saved with one opens with it and its banner ([Settings and their scope](settings.md)). |
| `Section Offset...` | | Move the cutting plane along its normal by the distance typed, from where it started. |
| `Flip Section` | | Show the other side of the cut, the plane where it is. |
| `Clip...` | | Cut the picture at a plane across X, Y or Z to see inside an assembly ([The Clip box](#the-clip-box)): the box's slider moves the plane as it is dragged, the position can be typed, Flip shows the other side and Off takes the plane away (item 1439). The cut faces are capped in each part's colour. Only the picture changes: the model, picking, measuring and every export are as without it, and the plane is not saved with the document. Closing the box, or another tab coming to the front, takes it away too. Greyed while the model has no parts; not on the View toolbar. |
| `Continuous Orbit` | `Ctrl+Shift+O` | While ticked, also on the Display toolbar, a drag let go keeps the view turning the way and as fast as it was dragged, until a click, Esc or any view command. The model is not rebuilt. |
| `Turntable...` | | Spin the view steadily about the vertical axis, slow, medium or fast, for a presentation or a recording; untick, click, Esc or a view command stops it. Settings > View > Stop spinning when DX-CAD loses focus, on at first, stops either when another window takes the focus. |
| `Turn the Model After a Run` | | Ticked at first. When Run Script (F5), an Assistant turn or a run of calls from Claude Desktop has built parts and ended without error, the view is fitted to everything, at the angle it is at, and then turned at the turntable's slow speed to show the model off; a press, the wheel or any key in the view stops it and leaves the view where it is, and does nothing else. Unticked, the view is only fitted. A run on change, made while you are at something else, fits and never turns; a run that fails, or that changes no part, leaves the view alone. |
| `Animate...` | | A short video of the model, for a presentation or a web page, from the view on screen: the Animate box ([The Animate box](#the-animate-box)) offers three choices, Explode and back (the parts come apart as an exploded view, hold, and come back together), Turn around (the camera goes once round the model) and Build it up (the parts arrive one at a time in the model's order); a tick, and turn while it moves, adds a turn to the first and the last; the Length, 3 to 30 seconds, 8 at first; the Size, Video 720p, Video 1080p, Square or Small GIF; and the Format, MP4 (H.264) or GIF. Preview plays it small in the box, looping, as it will be saved. Save... asks for the file and writes it under a bar with Cancel, which stops it and leaves no file. The parts move only as an exploded view or a camera moves them: no joints, no mates, never a feature before and after a change. Also on the Display toolbar; `dxcad animate` makes the same videos from the command line ([dxcad animate](cli.md#animate)). The recipes, sizes and formats, with a GIF of each recipe: [Animations](animate.md). |
| `Render...` | | A photo-real still of the model as a PNG, path traced with soft light, shadows and a quiet sky: the Render box ([The Render box](#the-render-box)) offers the Quality, Draft, Good or Final, the View, the Size and the Exposure in stops. Render... asks for the file and makes it as a job from a copy of the model, the window usable meanwhile, under a box with the picture's percent, the time so far and left, and Cancel, which stops it and leaves no file (item 1234). Greyed while the model has no parts. `dxcad render --quality` makes the same stills from the command line ([dxcad render](cli.md#render)), and an assistant's render_view takes a quality. The presets and what each does: [Photo-real renders](render.md). |
| `Save View as Camera...` | | Keep the 3D view on screen as a named camera in the project, one undo step, for close-ups and interiors in Render Pack... and Render Set in Blender...: the Save View as Camera box ([The Save View as Camera box](#the-save-view-as-camera-box)) asks its name and offers the eye's height, filled from the view with a Standing (1.6 m) button, Keep verticals upright and a lens in mm filled from the view's angle (item 1236). A camera of that name is replaced. Greyed with no part, hidden in 2D drafting; not on the View toolbar. |
| `Cameras...` | | The project's named cameras in a list ([The Cameras box](#the-cameras-box)): Go To looks through one in the 3D view, Rename gives it the name typed beside it and Remove takes it away, each one undo step (item 1236). Hidden in 2D drafting; not on the View toolbar. |
| `Shaded with Edges` | | Draw every part shaded with its face boundaries outlined. The mode at the start. |
| `Shaded` | | Draw every part shaded, without its edges. |
| `Wireframe` | | Draw every part as its edges alone. |
| `Translucent` | | Draw every part shaded with edges at about half opacity, so what is inside can be seen. |
| `Orthographic` | | Draw the 3D view without perspective, parallel edges parallel on screen, at the size perspective shows at the point the view turns about, so the switch does not jump there. Fit, the wheel, pan, orbit and Zoom Window work as in perspective. The document's saved view keeps it, and the last one chosen is how a new window starts. |
| `Perspective` | | Draw the 3D view in perspective, as DX-CAD always has: what is nearer is larger. A file saved before Orthographic opens in perspective. |
| `Theme` | | Light or Dark, switched at once and remembered between runs; light at the first. Light grades the background from white down to a pale grey-blue and draws a part with no colour of its own in steel blue-grey, outlined in near black; Dark grades from slate to near black and draws parts in pale blue-grey, outlined in near white. The sketch being drawn and its dimensions take a colour that reads on each. `dxcad render --theme` draws in either. |
| `Controls` | | The mouse and key presets, as Settings > Controls has them, one ticked and remembered between runs: DX-CAD (a left drag orbits, a middle drag pans, the wheel zooms), Classic CAD controls (middle-button orbit) and Touchpad (item 1563), for a laptop with neither wheel nor middle button: a one-finger drag orbits, Shift+drag pans and Ctrl+drag zooms, dragging up to come closer. Choosing Touchpad says its moves on the status bar. Under every preset a touchpad's two-finger scroll pans the 3D view and the sheet, and a pinch zooms about the pointer (on Windows a pinch comes as Ctrl+wheel, so Ctrl and a mouse's wheel zoom about the pointer too); a mouse's wheel zooms as before. With the 3D view focused, under every preset, the arrows pan, Shift+arrows pan finely, Alt+arrows orbit 15 degrees a press, and Ctrl+Up and Ctrl+Down, or + and -, zoom in and out. |
| `Script` | | Show or hide the model pane. |
| `Output` | | Show or hide the output pane under it. |
| `Parts` | | Show or hide the Parts dock on the left: the document's parts in model.py's order, a sub-assembly's parts listed under it as a tree, each with the operation that made it (extrude, revolve, fuse, place, hole...) and its placement when it was placed. Clicking a part picks it and puts the model pane's cursor on its statement, and a pick in the view marks its row. Under the list, the picked part's properties: its name (edit it to rename the part, as Rename does), volume, bounding box, a sheet part's flat size (its flat pattern's bounding rectangle, X by Y in mm; item 792), its material (a sheet part's spec's metal, else the part's own from its line's `material=`, else the Default material from Settings, marked "(default)"; choosing another here gives the picked part its own, written into its statement as `material=` and run, one undo entry (item 1347), with nothing picked it sets the default; a sheet part keeps its spec's), its mass in that material, its colour (click the swatch to choose one: it is written into the part's statement as `color=`, one undo entry, and the view draws the part in it; for a part used from its own file, item 1646, it asks whether in the file, for every assembly that uses it, or here only, written as `color=` on its `place()` line), and the file a placed or used part came from, with Open Source File to open it in a tab (item 576), found from the assembly's folder however the two were moved together. When a file the model uses with `use()` is saved, here or elsewhere, the model runs again and the status bar says so. The list is read again from the model after every change and is never edited on its own. Open at the first run; the choice is remembered. |
| `History` | | Show or hide the History tab beside Parts: every edit the undo history holds, oldest first, named as Undo and Redo name it ("Extrude sketch 5.0", "Fuse a, b", "Rename b to lid", "Pattern a 5 x 60"), under a Start row, the current one marked and the ones waiting to be redone greyed. Clicking an earlier entry undoes back to it and a later one redoes to it, step by step as Undo and Redo would. While a sketch is open its steps follow, and only they can be clicked. Open at the first run; the choice is remembered. |
| `Feature Tree` | | Open or close the Feature Tree dock: each part in the order the model builds it, and beneath it its features, the calls of the statement that makes it, innermost first, then its sketches and its mates in the model's order. A click on a row picks the part and puts the model pane on that row's line. Nothing in the tree is dragged or re-ordered: the order of mates changes only by editing the model. Closed until opened. |
| `Parameters` | | Open or close the Parameters dock: the model's named values as a form, read from the model pane as it is typed, never by running it. Each top-level `NAME = value` line is a field: a number or a text typed and taken on Enter, a true or false a tick box, a choice a drop-down, under the model's own comment headings. A comment on the value's line gives its unit and range (`WIDTH = 2400  # mm, 1200..4000`) or its choices (`FINISH = "paint"  # paint | galvanised | powder`). A value worked out from others (`DEPTH = WIDTH / 2`) is shown read-only with its expression. A change writes only that value into the model and rebuilds it, one Undo for both; a value outside its range is refused in plain words and nothing changes. Closed until opened. |
| `Project Browser` | | Open or close the Project Browser dock: the model's levels with their heights, each open drawing's views and each open drawing, and the model's schedules, under four headings in the document's order. A double click on a drawing brings its tab to the front, on a view brings its drawing's tab with the view selected, and on a level says its height. Under each drawing are its sheets, by number and name, and under each sheet its tables, by title or kind (parts list, table, notes, drawing register, revision table): one click on a sheet shows it in the drawing's tab, and on a table selects it there. The rows follow the drawing as sheets and tables are added or taken away (item 1437). Nothing in it is dragged or re-ordered. Closed until opened (item 1147). |
| `Measurements` | | Open or close the Measurements dock on the right: every measurement Measure took in the document in front this session, a row each, newest last: its number, its kind (Point, Length, Radius, Area, Distance, Distance and angle, Centre distance), its value as Measure's panel says it, in the document's decimals, what was picked and the time. A first pick is a row of its own; the second pick that measures from it takes that row over, as the panel's words do. Copy as CSV puts the table on the clipboard with a header row; Clear empties it. Each document has its own list; it empties when the document closes, is never saved in the file and changes nothing in the model (item 1571). |
| `Assistant` | `Ctrl+Shift+A` | Show or hide the Assistant dock, along the bottom of the 3D view until it is moved (after an update from a version that kept it down the side it is moved to the bottom once, and then stays where it is put), "Assistant (powered by Claude)", also on the Display toolbar: type a request and Claude builds or changes the document in front with DX-CAD's own tools, each step shown in the chat, written into the model and one Undo, a render shown inline. It uses your own Anthropic API key (Set Key, or Settings > Assistant's own API key field with Save Key, Forget Key and Test), kept encrypted for you by Windows, in the login Keychain on macOS and by the Secret Service (secret-tool) on Linux, and for the session where neither can; Test makes one small request and says whether it connected and how many models the provider lists, or that the key, the address or the network is wrong, and fills the Model list with the provider's own models, as Refresh beside it does (OpenAI's embedding, speech, transcription, image and moderation models left out), kept with the date for when nothing can be read; nothing is sent until you enable it, and the first use says what is sent (PRIVACY.md). While a turn runs, an hourglass drawn as a wireframe turns a quarter between steps (still when Windows' animations are off), a bar shows the steps done over the steps Claude planned, and a line says what is happening now, also on the status bar while the dock is shut. Stop ends a turn; the tokens each turn used show under the chat; Settings > Assistant chooses the provider (your own Anthropic key; OpenAI; Azure OpenAI, a deployment in your company's own tenant; Google Gemini; an OpenAI-compatible endpoint, such as a company gateway or a local model under Ollama or LM Studio, which needs no key; or the DX-CAD account), its model (for Azure OpenAI the deployment's name) and its address; the dock's title names the provider, keys are kept per provider, each provider's note on what it is sent shows the first time it is used, and switching keeps the chat. Each document has its own chat. Asked to change a part by its name ("add returns to sheet"), an answer that builds the part again under a new name where the part is asks first, with nothing written yet, whether to change the part or make a copy: Yes changes the part itself, its solid and its line in the model, and No keeps it and places the new part beside it, 20 mm clear, named as a copy; a request that asks for a copy in so many words gets the copy without the question. Either way the answer is one Undo. |
| `Start Page` | | Bring back the start page in the view's place: New, Open, the recent files, the launch examples as pictures (one click opens an example as a new unsaved tab, "NAME (example)", and builds it; nothing is written until Save, which starts in Documents\DX-CAD and puts any file the example reads beside it), a link to these docs, and Connect Claude Desktop, which links Claude Desktop to this copy of DX-CAD in one click: with no DX-CAD in Claude Desktop's settings it writes this one, driving the open window, as `dxcad serve --install` does, says "Connected to Claude Desktop." and offers Restart Claude Desktop now, which closes Claude Desktop and opens it again once you have said yes; with this copy's already there it says "Connected to Claude Desktop." and nothing else; with another copy of DX-CAD there (an old environment, another install) it asks one question, "Claude Desktop is linked to another copy of DX-CAD. Link it to this one?", with Link to this copy and Keep, and keeps the old settings beside the new; and with no Claude Desktop on the machine it says so, with where to get it, and writes nothing. The Python with a console (`python.exe`) and the one without (`pythonw.exe`) of one folder are one copy, and the one written is always the first, whichever started the window. The page is up when DX-CAD starts with nothing open and when the last tab closes, and gives way the moment a document opens. |
| `Toolbars` | | Show or hide each of the six toolbars: View (Fit, Zoom Window, Measure and the seven views), Display (the four modes, Section View, Continuous Orbit, the Assistant and Animate), Edit (Undo, Redo, Rename, Duplicate, Delete), Sketch (the drawing tools, then the sketch actions), Operations (Run Script, Extrude, Revolve, Fuse, Cut, Common, Pattern) and Sheet Metal (Base Flange, Flange, Export Flat Pattern, Show Flat Pattern). Then one toolbar for each menu, so that every menu command is also on a toolbar: File Menu, Edit Menu, Select Menu, View Menu, Model Menu, Sketch Menu, Sheet Metal Menu, Drawing Menu, Project Menu, Tools Menu, Window Menu and Help Menu, each with every command of its menu that the six above do not have, in the menu's order, each with an icon of its own. They are hidden until you switch them on here, in View > Toolbars. Left out are Open Recent's list of files, these toggles themselves, the add-ons' commands, which come with each add-on's own toolbar, and File > Import... and the File menu's later commands, which would put the Edit toolbar on a row of its own in a 1366 px window, and the Sketch menu's Pick tools, which would make the Sketch Menu toolbar wider than such a window. The same list is on the right-click menu of any toolbar; the choice is remembered between runs. On every start the toolbars stand from the top left in the menus' order: File Menu, then Edit Menu and Edit, Select Menu, View Menu, View and Display, Model Menu and Operations, Sketch Menu and Sketch, Sheet Metal Menu and Sheet Metal, Drawing Menu, Project Menu, Tools Menu, Window Menu and Help Menu, and last each add-on's, in the order of its menu; one switched off leaves no gap, and one dragged elsewhere is back in its place at the next start. When the window is too narrow for them in one row, the toolbars wrap to the next. When their rows would take more than four tenths of the window's height, as every toolbar shown on a 1366 x 768 screen does, their icons are drawn smaller than 24 px, a step at a time and never under 16 px, until the rows fit; a taller window keeps 24 px icons, and the order stays (item 1509). A toolbar button has the toolbar's own grey background, and a checked one (the view looked from, the display mode, Measure while it is on) a pale blue one with a blue edge. |
| `Toolbars...` | | Every toolbar in one box, the Toolbars box, in the order they stand: tick the ones to show, or Show All or Hide All, and OK shows and hides them together; Cancel changes nothing. Also from the Toolbars... button in File > Settings. |
| `Reset Layout` | | Put every dock back where a fresh install has it: the model pane on the right, the output pane and the Assistant under it along the bottom, Parts, History and the drawing's properties as tabs on the left with the Feature Tree under them, none floating. Which docks are open stays as it is. The Assistant's remembered place and height are forgotten, so it opens along the bottom at the next start too. |

### Model

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Run Script` | `F5` | Run the pane's model and bring the document level with what it builds. A model that fails is shown in the pane, not in a box: its line marked in the margin and underlined, the cursor put on it, what went wrong in plain words in a strip under the pane (Copy Details copies the whole error, its kind and its trace), and "model.py line N: ..." on the status bar. The next good run clears it. A build that takes more than half a second shows the busy cursor and counts on the status bar ("Building model.py... 3 s, Esc to stop"), and then says how long it took. While it builds the window takes nothing but Stop: the view, the Parts list, the menus, the toolbars and the editor take no clicks and no keys, and none is kept for after. Stop, a button on the status bar, and `Esc` end the run at the model's next line with the document as it was before it; a run on change and an Assistant turn are held and stopped the same way, the turn as its own Stop ends it. |
| `Run on Change` | | Keep running it whenever the file on disk changes, for an editor in another window. |
| `No Time Limit` | | Let a run take as long as it likes, instead of the window's limit, a minute unless Settings > Runs says otherwise. Remembered between sessions. |
| `Check Model` | | Run the model and say what it would change, without changing anything. |
| `Show in Script` | | Put the cursor on the line of the model that built the picked entry. |
| `Adopt Parts` | | Write every part the model does not build to a file beside the project, and add the line that reads it back. |
| `Save to Its Own File` | | On an assembly, with one part picked that the assembly's own model builds (a virtual part): write it as a part file, NAME.dxcprt, beside the assembly, and replace its statement in the model with `place(NAME, use("NAME.dxcprt", part=NAME))`, so the assembly uses it from there, where it was, and run it; one Undo takes the statement back. The file carries a model that builds the part (item 1646): its own statement with the variables and named values it needs, and its colour, part number, material and properties, so it opens as a part drawn in its own file does and its sizes can be changed there; the assembly reads it back with its colour, identity and flat pattern. Where the statement cannot stand alone (it needs a value a line building another part gives, say), a box says so and what the file will keep, its shape, colour, part number, material and properties, before anything is written. Also on the view's right-click menu while it applies. An assembly not yet saved is asked to be saved first. |
| `Fuse` | | Make the picked parts (two or more; Ctrl+click adds one) one new part, `fuse` by name. The inputs stay in the model as plain variables the new part's line is built from. Also on the Operations toolbar; hidden in 2D drafting. |
| `Cut` | | As Fuse, taking the other picked parts away from the first picked. On a sheet part a through cut normal to one face, round, rectangular or a rounded slot in any direction, and clear of the bends, is kept as that face's hole, cutout or slot, and the part stays sheet metal with no question. Such a prism through one face that runs on across a bend is cut as it will be bent, its outline on that face carried onto the flat and wrapped round the bend, as the shop floor cuts it on the flat and then folds it, since the straight tool's bite into a bend unfolds to no outline: the part stays sheet metal, nothing is asked, the status bar says "Cut across the bend as it will be bent: cut on the flat, then folded." and one Undo puts it back (item 923); see [sheetmetal.md](sheetmetal.md#cut-across-a-bend). A through cut of any other outline of lines and arcs normal to one face, clear of its edges and the bends, such as a window with rounded corners, is kept as that face's cut-out, its arcs cut as true arcs in the flat's DXF (item 959). Any other across a bend or a corner is refused, and any other cut asks whether to lose the flat. |
| `Common` | | As Fuse, keeping only where the picked parts overlap; parts that do not meet are refused. |
| `Pattern...` | | Repeat the one picked part as one new part, `pattern` by name: linear (along X, Y or Z, how many, how far apart), circular (about X, Y or Z through the origin, how many, over what angle) or grid (how many along X and along Y, how far apart each way). The original stays in the model as a plain variable the pattern's line is built from. A count below 2 is refused. Hidden in 2D drafting. |
| `Pattern Feature...` | | Repeat the picked part's drilled feature, a `hole`, `countersink` or `counterbore` whose centre the model gives as `world=` numbers, across the same part, asked as Pattern... asks. The model's line becomes the one drill given every position, and the part is rebuilt. Places off the face or overlapping each other are refused with nothing cut. Hidden in 2D drafting. A part extruded from a Sketch works too when a circle inside its outline is the hole: the copies are written into that sketch as circles and the part is rebuilt; a circular pattern turns about the centre of another circle or arc of the sketch, the outline's by default, or a centre typed, and copies that would leave the outline or overlap are refused before anything is written. With faces of one part picked instead (item 1460), a hole's bore and floor, a pocket's walls and floor or a boss's sides and top, the feature is those faces whatever made it: linear or circular (about an axis through the origin), the part's line becomes its expression in `linear_feature_pattern` or `circular_feature_pattern` with the faces' numbers, tried once first; a grid is refused, being two linear patterns. Mirror, a pattern along a curve and a fill pattern of a feature are model calls: `mirror_feature`, `curve_feature_pattern` and `fill_feature_pattern`. |
| `Text...` | | Letters as a solid, `text3d` by name: the text, the bundled DejaVuSans (the default) or a font of the system's, the height of its capitals and its depth; with a planar face picked, raised on it or sunk its depth into it and cut, the part changing in place, and with nothing picked a part of its own on the XY, XZ or YZ plane. One undo entry. A font that is not found is refused. |
| `Box...` | | A new part, a box with its corner at the origin, from [the Box box](#the-box-box): its name and its width, depth and height in mm. Writes `part(NAME, make_box(W, D, H))` at the end of the model and runs it, one step for Undo; over an empty part the untouched template gives way to it. |
| `Hole...` | | With one flat face of a part picked, drill a round hole into it from [the Hole box](#the-hole-box): its centre (where the face was clicked, else the face's middle, as numbers you may change), its diameter, and a depth or Through. The part's line in the model becomes its expression drilled by `hole`, the face named by the way it faces, and the model is run, one step for Undo. Refused, with nothing written: a face that is not the outermost of its part facing that way (the model has no other name for it), a part the model does not build in its own line, and a part moved after its line by `place` or a mate. |
| `Fillet...` | | With a part picked, or edges of one part (Ctrl+click adds one), round its edges from [the Fillet box](#the-fillet-box): the radius, and every edge of the part or the edges picked. The part's line becomes its expression rounded by `fillet_all`, or by `fillet` with the picked edges' numbers in `edges(...)` of what the line built, counted from 0, and the model is run, one step for Undo. The fillet is tried once first: a radius the part cannot take is said in words and nothing is written. |
| `Shell...` | | With faces of one part picked (Ctrl+click adds one), hollow the part to a wall of even thickness from [the Shell box](#the-shell-box), the picked faces left open. The part's line becomes its expression hollowed by `hollow`, with the picked faces' numbers in `faces(...)` of what the line built, counted from 0, and the model is run, one step for Undo. The shell is tried once first: a wall the part cannot take is said in words and nothing is written. |
| `Draft...` | | With faces of one part picked, tilt them from [the Draft box](#the-draft-box): the angle in degrees and the neutral plane, XY, XZ, YZ or one of the model's datum planes, about which the faces turn. The part's line becomes its expression drafted by `draft`, with the faces' numbers, the angle and the plane, and the model is run, one step for Undo. The draft is tried once first: one the part cannot take is said in words and nothing is written. |
| `Loft...` | | With two or more flat faces picked in order (of any parts), make a new part through their outlines from [the Loft box](#the-loft-box), which asks its name. Each outline is written as the `Sketch(...)` calls that draw it, its straight lines and arcs in numbers, so the new line is `loft([... .wire(), ... .wire()])`, the call you could type; the parts the faces were read from stay as they were. The model is run, one step for Undo. An outline with another curve than lines and arcs is said in words and nothing is written. |
| `Sweep...` | | With one flat face and the edges of a path picked (the edges joined end to end, in one plane), make a new part from [the Sweep box](#the-sweep-box), which asks its name: the face's outline carried along the path, written as `sweep(... .face(), ... .path())` over the `Sketch(...)` calls that draw them. The model is run, one step for Undo. Edges that do not join or that leave one plane are said in words and nothing is written. |
| `Thread...` | | With one round face of a part picked, a rod or a bore, model an ISO metric coarse thread on it from [the Thread box](#the-thread-box): its size, M3 to M24, every diameter from ISO 724's table; its length from the face's end (the whole face when left empty); and its hand. A rod is cut down to the thread's minor diameter and its ridge wound round it; a bore has what a tap takes out cut from it. The part's line becomes its expression threaded by `modelled_thread` with the face's number in `faces(...)` of what the line built, counted from 0, and the model is run, one step for Undo. The thread is tried once first: a face of the wrong size is said in words and nothing is written. The same thread, the helix it is wound on and a sweep along a helix are model calls of their own: `modelled_thread`, `thread_solid`, `helix` and `sweep(..., frenet=True)`. |
| `Standard Part...` | | A new part from [the Standard Part box](#the-standard-part-box): an ISO 4017 hex bolt, an ISO 4032 hex nut or an ISO 7089 plain washer (normal series), M3 to M24, and a bolt's length from the lengths ISO 4017 lists for its size, every size from fixed tables in DX-CAD. The bolt's head stands on the XY plane with its shank down the Z axis; a nut and a washer stand on it. Its thread is cosmetic (a nut remembered as tapped), or modelled on request as `Thread...` models one. Writes `part(NAME, iso_bolt('M10', 40.0), properties={'description': 'ISO 4017 M10 x 40'}, material='steel')` (or `iso_nut`, `iso_washer`) at the model's end and runs it, one step for Undo: the part is named by its standard and size unless you type another name, and the bill of materials describes it by them either way. |
| `Explode Step...` | | With parts picked, add one step of the exploded view from [the Explode Step box](#the-explode-step-box): the direction, X, Y or Z either way, and the distance in mm. Writes `explode_step(PARTS, (x, y, z), DISTANCE)` at the model's end and runs it, one step for Undo, and draws the view fully exploded if it was assembled. A model's steps add up in the order written; View > Explode... then draws them (a factor of 1 is the steps as written, 0 assembled) instead of spreading every part out from the middle, with a thin grey trail line from each moved part's home to where it is drawn. Only the drawing moves: picks, measures and edits act on the parts where they are. |
| `Assembly Sequence...` | | Show the steps of the model's assembly sequence in [the Assembly Sequence box](#the-assembly-sequence-box), each with a step number field, and play them in the order the numbers set. A sequence is written in the model as `sequence([step(PARTS, (x, y, z), DISTANCE, SECONDS), ...])`: each step brings its parts (a group moves as one) in from DISTANCE mm along the direction to where the model puts them, taking SECONDS, after the step before it. A step without `number=` is numbered by its place in the list; steps of the same number play in the order written. OK writes each step's number into its `step(...)` as `number=N` and runs the model, one step for Undo. The rows cannot be dragged: the order changes only by the numbers or the script. Animate's Assembly sequence choice, the 3D web page's Play sequence and an exported video play it. |
| `Insert Part...` | | Place a part file (`.dxcprt`) or an assembly file (`.dxcasm`) in the model (item 1641): the file, with a "..." button, the name it has here and where it goes, at X, Y and Z in mm and turned about X, Y and Z in degrees, all typed. OK writes one `place(NAME, use(...), at=..., rotate=...)` line, the path from the project's folder, and runs the model, one step for Undo. A part file of one part is used by that part (`part=`); an assembly, or a part file of several, as one sub-assembly (`as_group=True`). Edit > Duplicate and Model > Pattern... of a part read from its own file write another `place()` of that file for each copy, with its own `at=` and `rotate=`, after the original's line and not held by its mates. |
| `Replace Part...` | | With one part picked that the model reads from a part file (`use(...)` in its line, as Save to Its Own File writes it), choose another part file to read it from (item 1469). Its line's `use(...)` names the new file, as a path from the project's folder; each of its mates whose faces (`'>Z'`, `'hole 1'`, `'cylinder 2'` and the rest) the new part still has is kept, and each that names a face it has not is left out of the model, a comment in its place saying which mate and why, and named on the status bar. The model is run, one step for Undo. A file of several parts gives the part of the same name. Mate order still changes only by editing the model. |
| `Split Part...` | | With one part picked, cut it in two from [the Split Part box](#the-split-part-box): by the XY, XZ or YZ plane moved along its normal, the part keeping the piece on the plane's negative side and a second part, named in the box, taking the other. The part's line becomes `split(...)[0]` and a copy of it right after, registered under the second name, `split(...)[1]`; the model is run, one step for Undo. A plane that does not cut the part into exactly two pieces is said and nothing is written. The model call `split(shape, plane)` also takes a face, a curved one among them. |
| `Move/Copy Body...` | | With one part picked, move its body from [the Move/Copy Body box](#the-movecopy-body-box): distances along X, Y and Z, and a turn in degrees about an axis (X, Y or Z) through the middle of its bounding box, turned first; or tick Move a copy to leave the part where it is and move a copy of it, named in the box. The part's line, or its copy's right after it, is wrapped in `move_body`, and the model is run, one step for Undo. |
| `Mate...` | | With two faces picked, the first on the part to move and the second on a part placed before it, place the one against the other: coincident, concentric (a hole's or a cylinder's wall picked, or its round edge: in thin sheet a hole may be picked by its edge, item 1640; a straight edge or a corner is refused), a distance or an angle, or (item 1347) parallel, perpendicular, tangent (a flat face against a cylinder's wall) or symmetric (the mid plane between the picked face and its opposite on the other part's). A limit, a range on a distance or an angle, is written in the model as `limit=(low, high)`. Writes `mate` into the model and runs it, as one undo entry; a mate the parts cannot meet with the mates before it is refused. The Parts dock's Mates row says what freedom a mated part has left. |
| `Suggest Mates...` | | With a part picked, list the mates its features allow against the parts near it, best first: a cylinder to a hole it fits as concentric, opposed faces as coincident and as distance with the measured gap. Picking a row shows where the part would go. Check the ones to add and Accept Checked, or Accept All; each is written as its own `mate` and undo entry, and nothing is added without the accept. Ranked by how often you accepted the same kind of pair before. Moving a part near another says on the status bar that mates are suggested. |
| `Edit Mate...` | | With a mate's row picked in the Feature Tree (also on that row's right-click menu, or a double click on it): change the mate's kind, and its value in mm or degrees, in [the Edit Mate box](#the-edit-mate-box). The new `mate` is written on the same line of the model and the model run, one step for Undo; a mate the model refuses leaves the model as it was. A mate made in a loop or from variables is not rewritten: the window names its line and shows it. |
| `Delete Mate` | | With a mate's row picked in the Feature Tree (also on that row's right-click menu): take that mate's line out of the model and run it, one step for Undo. The part keeps its other mates. |
| `Play Motion` | | Turn the gear train the model drives (item 1313): the part `drive(part, rpm)` names, at its speed, and every part its gear, internal and same relations reach, by their ratios, each about the axis of its concentric mate, or its own round axis when it has none, until Play Motion is pressed again, which puts every part back. Only the drawing moves. Chain relations turn their sprockets, the chain drawn as a band round both, and a wheel's roll relation carries the part it is fitted to along (item 1351). The model's timeline of spin, move and turn steps plays with it (item 1352). A model with no drive and no timeline says so; a part reached two ways at different speeds is said in words. Whatever stops it starting is said in a box as well as on the status bar, and the menu item is left unticked: nothing built yet (an example opened and not run: press F5 first), no drive, a train that cannot turn, a loop that will not close where it starts, or a drive whose joint is already at the end of its range (item 2015). The status bar says when it starts, "Playing the motion: bottom_block, 20 mm a second" (or the drive's rpm, or the timeline and its length), and when it stops by itself, "Motion stopped: bottom_block reached the end of its range": the menu item is then unticked and the parts stay where it took them until Play Motion is chosen again (item 2016). |
| `Check Collisions at Steps...` | | Play the model's motion (its `drive()`'s gear train, or its timeline) in [the Check Collisions at Steps box](#the-check-collisions-at-steps-box) and list, in words, every step where two parts overlap, as `dxcad interference MODEL --motion SECONDS` does: the time, the step, the two parts and the volume they share (item 1470). The step picked in the list is shown in the view, the parts where the motion has them then and what they share in red, until the box is closed. Nothing is moved or fixed: the parts stay as the model makes them. A model with no motion says so in the status bar. |
| `Printability` | | Say whether the picked entry will print: its mass, its overhangs and its thinnest wall, in a box and in the output pane. |
| `Show Overhangs` | | Tick to colour the picked entry's overhanging faces in the view; picking something else, or unticking, takes them down. A Run, undo or edit that changes the entry's shape colours the new faces. |
| `Printing Material...` | | Choose the filament the report assumes: PLA, PETG, ABS, ASA or TPU. PLA to begin with. |
| `Bill of Materials...` | | List the parts as `dxcad bom` does: parts a model placed from one source as one shape are one line with a count, every other part a line of its own, with volume, mass in the printing material and size. Save CSV... writes what `dxcad bom --csv` prints. Hidden in 2D drafting. |
| `Mass Properties...` | | For the picked parts, or every part with none picked: each part's volume, surface area, mass at its material's density (its own material, else the default one; a material with no density in the table says "no density"), centre of mass, bounding box and principal moments of inertia about the centre of mass, smallest first, from the kernel's own integrals, in mm, g and g·mm² to six significant figures, then the parts together. Copy puts the words on the clipboard; Save as CSV... writes a row a part and a totals row last, each number in full. Nothing in the model changes ([The Mass Properties box](#the-mass-properties-box), item 1572). Hidden in 2D drafting. |
| `Datum Plane...` | | A datum plane (item 1340), a plane to sketch on that is no part: offset from the picked face (or XY) by a distance asked, at an angle asked about the picked edge from the picked face it lies on, through three picked points, or normal to the picked edge at the picked point. Written into model.py as `datum("Plane 1", ...)` with the points in numbers (`Plane.XY.offset(20.0)`, `plane_at_angle(...)`, `plane_through(...)`, `plane_normal_to(...)`) and run, one Undo. Drawn in the view as a thin orange square with its name and listed under Datums in the Feature tree; an export leaves it out, being no part. |
| `Datum Axis...` | | A datum axis (item 1340): through two picked points, along the picked straight edge, or normal to the picked face through its centre, written as `datum("Axis 1", axis_through(...))` or `axis_normal_to(...)`, drawn as a thin orange line with its name. With a datum axis in the model, Revolve... asks first whether to turn about it. |
| `Check Interference...` | | Check every pair of parts as `dxcad interference` does, list the pairs that overlap with the volume they share, and show each overlap in red in the view until the dialog is closed. Given a clearance in mm in the box, also list the pairs closer than it, each with its gap and a red line between its nearest points. Hidden in 2D drafting. |

### Sketch

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Sketch on Face` | | Start a sketch on the picked planar face. |
| `Sketch on XY` | | Start a sketch on the XY plane. |
| `Sketch on XZ` | | Start a sketch on the XZ plane. |
| `Sketch on YZ` | | Start a sketch on the YZ plane. |
| `Sketch on Datum...` | | Start a sketch on one of the model's datum planes, chosen from a list (item 1340); greyed while a sketch is open or with none. |
| `Import DXF...` | | Bring a DXF's profile into the model as a sketch: [the Import wizard](#the-import-wizard), from its first page, picks the file, the plane to draw it on, a scale and the layers. Its LINE, ARC, CIRCLE, LWPOLYLINE (bulges as arcs) and POLYLINE entities are read on every layer, in millimetres by the file's `$INSUNITS` (millimetres when it says none), then scaled; ends within 1e-6 mm are joined, so each closed chain is a loop ready to extrude, a loop inside another a hole. The sketch is written into model.py as its own lines, named after the file (`plate.dxf` gives `plate_dxf`), so the file stays the model and the DXF is not needed again; the lines and the status bar say what the file held that is not read (text, dimensions, splines, blocks and the rest). A model can also call `import_dxf(path, plane, scale=, offset=, layers=)` itself. |
| `Line` | | The drawing tool a sketch starts in: each click puts a point down, joined to the one before. Escape comes back to it from any tool, ending the figure being drawn. Return, a double click, Finish Figure or choosing a tool that draws a figure of its own ends the chain where it is, and the next click starts a new figure: a sketch holds many figures, open or closed. While a sketch is open the status bar reads where the pointer is on the sketch plane in millimetres, the snap firing there, and the measurement the live tool is waiting for: a line's length and angle, a rectangle's width and height, a circle's radius, an arc's radius and included angle, a polygon's across-flats and side, a slot's length and width, an ellipse's two half-axes. Typing a number instead of clicking opens a small entry beside the pointer for those measurements: Tab moves between the two, Return puts the point down at exactly that size and Escape goes back to clicking; lengths are millimetres and angles degrees. As each figure is finished the script pane shows it, written as `sketch = (Sketch(...)...)` after the model that was there, so the numbers can be read while drawing; Cancel Sketch takes the line out again, an extrude or revolve writes the part in its place, and typing in the pane while drawing leaves it to you. Anything the sketch refuses, a click it cannot draw, a corner too small for its fillet, an offset the shape cannot take, a constraint the others leave no room for, is shown in a box that says what was asked, why not and what would work, and the same words go to the output pane; the sketch is left as it was. The live tool is checked on the Sketch toolbar and named on the status bar, and a line from the last point follows the pointer. |
| `Rectangle` | | Two clicks, one corner and then the opposite one, put down an axis-aligned rectangle as four points in a closed loop, ready to constrain or extrude. The outline follows the pointer after the first corner. It is a figure of its own, drawn beside whatever else the sketch holds. |
| `Circle` | | Two clicks, the centre and then a point on the rim, put down a real circle, written into the model as one `circle` call. The rim follows the pointer after the centre, and the status bar reads the live radius. Circles are drawn beside whatever else is there: inside a closed outline they are holes, and on their own the largest is the outline. A rim on the centre draws nothing and says so. |
| `Arc` | | A three-point arc in the chain being drawn: its start (the last point, or a first click on an empty sketch), its end, then a point on the arc. Three points in line draw a straight segment and say so. An end on the first point closes the loop. |
| `Centre Arc` | | An arc about a centre, going anticlockwise: the centre, the start (the last point, or a click on an empty sketch), then the end, which lands on the circle towards the click. The status bar reads the radius. An end on the first point closes the loop. |
| `Polygon` | | A regular polygon: the centre, then a corner on the circle around it. The number of sides, 3 to 24, is asked every time the tool is chosen, the last answer offered (6 the first time). The corners are points in a closed loop, ready to constrain or extrude. A figure of its own, beside the others. |
| `Slot` | | Two centres, then a click as far from the line through them as half the slot is wide: two parallel sides capped by half circles, written into the model as one `slot` call. The status bar reads the width. A figure of its own, beside the others. |
| `Ellipse` | | The centre, the end of the major axis, then a click as far from that axis as the minor half-axis is long: an exact ellipse, written into the model as one `ellipse` call. The status bar reads each half-axis as it is drawn. A figure of its own, beside the others. |
| `Spline` | | A smooth curve through every point clicked, ended by a double click or Return. It is left open: Close Sketch joins its last point to its first with a straight line, when that is wanted. It needs three points at least; with fewer, Return says so and draws nothing. A figure of its own, beside the others. |
| `Centreline` | | A tool: two clicks put down a construction line between them (item 1337), drawn dashed, a figure of its own that is never part of what is built. Revolve turns the profile about the last one drawn, in place of the plane's x axis, and draws it while the angle is asked. |
| `Done with Line` | | Leave the live tool, as Escape does: the figure being drawn is ended where it is and Line is live again; Trim and Break are left without ending anything. The entry is named for the live tool ("Done with Break") and is first on the right-click menu while a sketch is open, where Cancel Sketch is last. Return does the same when no figure is under way; part way through one it ends the figure, as it always has. The status bar ends with what the live tool waits for and "Esc or Enter when done", and once figures are set aside it counts them and all their points ("7 figures, 14 points"). |
| `Finish Figure` | | End the figure being drawn where it is, open, and leave the sketch open for the next, as Return and a double click do; it is also on the right-click menu. Extrude and Revolve take every closed figure: side by side they are separate solids, and one inside another is a hole. |
| `Close Sketch` | | Close the figure being drawn, so it can be extruded or revolved; the figures finished before it are left as they were. |
| `Cancel Sketch` | | Throw the sketch away and leave the document as it was. |
| `Horizontal...` | | Make the segment last under the cursor horizontal, or one asked for by number from 0 when the cursor was over none or has not moved over the view since the last constraint action; the points move as little as they can. |
| `Vertical...` | | Make a segment vertical, the one under the cursor or one asked for by number. |
| `Coincident...` | | Put two points in the same place: the first is the one under the cursor, or asked for by number like the second. |
| `Dimension...` | | Make a segment, the one under the cursor or one asked for by number, the length asked for. A constraint that cannot be met with the others is said in the status bar and changes nothing. |
| `Constraints...` | | List the sketch's constraints and remove the one chosen; the points stay where they are. |
| `Radius...` | | Fix a circle's radius, the circle asked for by number from 0 in the order drawn; its centre stays where it is. On a sketch with arcs, a circle or an arc is chosen from a list, an arc named by its segment's number, and the arc's ends stay on their neighbours. |
| `Diameter...` | | Fix a circle's diameter, as Radius does. |
| `Tangent...` | | Make a segment's line, the one under the cursor or one asked for by number, touch a circle asked for by number. On a sketch with arcs, a straight segment or a circle is chosen, then a circle or an arc, so a line or a circle can touch an arc. |
| `Concentric...` | | Give two circles, asked for by number, one centre; on a sketch with arcs, any two of its circles and arcs, chosen from a list. |
| `Equal...` | | Make two segments the same length, or two circles or two arcs the same size, each chosen from a list. A constraint on circles or arcs that cannot be met is said in the status bar and changes nothing. |
| `Pick Horizontal` | | The first of the constraint tools (item 1333), one for each constraint above. A tool, like Trim: while it is live each click picks what is under it, and once it has what the constraint joins the constraint is added, as Horizontal... adds it, so the model and Undo are the same. Pick Horizontal takes one line. The picks so far light up, the status bar says what the tool wants next, a click on nothing it takes says so in a box, and it stays live for the next until another tool is chosen or Esc is pressed. Each constraint is drawn as a small symbol beside what it joins (H, V, C for coincident, the length, R and D, T for tangent, O for concentric, = for equal); a click on a symbol picks that constraint, its symbol lit, and Delete removes it, one Undo putting it back. View > Constraint Symbols hides them. |
| `Pick Vertical` | | Pick one line, made vertical. |
| `Pick Coincident` | | Pick two points, put in one place; the second may be an end of a construction line set aside, which stays where it is (item 1349). |
| `Pick Dimension` | | Pick one line; its length is asked for, the one drawn offered. |
| `Pick Radius` | | Pick a circle or an arc; its radius is asked for, the one drawn offered. |
| `Pick Diameter` | | Pick a circle or an arc; its diameter is asked for. |
| `Pick Tangent` | | Pick a line and a circle or an arc, or a circle and an arc, in either order, made to touch. |
| `Pick Concentric` | | Pick two circles or arcs, given one centre. |
| `Pick Equal` | | Pick two lines, two circles or two arcs, made the same size; a line and a circle are refused in words. |
| `Pick Perpendicular` | | Pick two lines, made square to each other (item 1334, with the seven below). |
| `Pick Parallel` | | Pick two lines, made parallel. |
| `Pick Angle` | | Pick two lines; the angle between them, 0 to 180 degrees as they are drawn, is asked for, the one drawn offered. |
| `Pick Collinear` | | Pick two lines, put on one line. |
| `Pick Symmetric` | | Pick two points, then the line they are mirrored across: a line of the figure, or a construction line set aside such as a centreline, which stays where it is (item 1349). |
| `Pick Midpoint` | | Pick a point and a line, in either order: the point goes to the line's middle. |
| `Pick Fix` | | Pick a point, a line, an arc or a circle: it is held where it is, a line or an arc by both its ends and a circle by its centre and its size. |
| `Pick Point on Curve` | | Pick a point and a line, a circle, an arc or a construction line set aside (item 1349), in either order: the point goes onto it, a line's past its ends if need be. A constraint the others leave no room for, or decide already, would over-constrain the sketch and is refused in words naming the ones it conflicts with: "Parallel 0-1-2-3 would over-constrain the sketch: it conflicts with Horizontal 0-1, Horizontal 2-3". Each is also a model name for `constrained`: `Perpendicular`, `Parallel`, `Angle`, `Collinear`, `Symmetric`, `Midpoint`, `Fixed`, `OnLine` and `OnCircle`. |
| `Pick Horizontal Distance` | | Pick two points; how far apart they are along the sketch's x is asked for, the one drawn offered (item 1335). Every dimension, a length, a radius, a diameter, an angle and these two distances, is drawn on the sketch as its value with arrows (an arc for an angle); a double click on one opens a small box at it holding its value: Enter solves the sketch again by what is typed, one Undo, and Escape leaves it. The box takes a number, one of the model's values by name (`width`), or `width = 30`, which makes the dimension that value of the model: when the part is made, `width = 30` is at the top of model.py (or the model's own width is set to 30) and the constraint reads `Distance("0", "1", width)`, so the Parameters form changes it. |
| `Pick Vertical Distance` | | Pick two points; how far apart they are along the sketch's y is asked for. |
| `Fillet Corner...` | | Round a corner where two straight segments meet, the point under the cursor or one asked for by number, with an arc. The radius is asked every time, the last one offered (2.0 the first time). One too large for the corner is said in the status bar and changes nothing. |
| `Chamfer Corner...` | | Cut a corner straight across, the same distance back along each side, picked as Fillet Corner picks. The distance is asked every time, the last one offered (2.0 the first time). |
| `Offset...` | | Replace the closed sketch with its offset by a distance that is asked for, outwards, or inwards when negative, so a wall, a clearance or a gasket comes from a shape already drawn. Corners going outwards are rounded. After the distance it asks whether to keep the original, Keep both offered: kept, the offset and the original are the outline and the hole of one sketch, whichever is outside, so a gasket or a wall is one step; Replace swaps the loop for its offset. An inward offset the shape cannot take is said in the status bar and changes nothing. An open chain, one line or arc or several (item 1348), is copied beside itself instead, the distance to its left as drawn or to its right when negative, its corners meeting where their offsets cross and its arcs staying arcs; the original stays, and both are set aside as figures of their own. |
| `Trim` | | A tool, like Line: while it is live the piece under the pointer lights up, and each click cuts the piece of line, arc, circle, ellipse or spline there back to where it next crosses another figure, or to its own end. A chain opens or comes apart there, a circle becomes the arc that is left and an ellipse the elliptical arc, and a slot is cut as its lines and caps. It stays live until another tool is chosen or Esc is pressed; a click on nothing, or on a piece that crosses nothing, says why in a box. |
| `Mirror...` | | Copy figures across a line, keeping the originals or replacing them: every figure or one, across the X or Y axis of the sketch plane or any straight segment drawn. |
| `Pattern...` | | Repeat a circle inside the outline of the sketch being drawn, as one sketch step: linear along the sketch's x or y, circular about the centre of another circle or arc or a centre typed, or a grid. Copies that would leave the outline, or overlap a hole or each other, are refused and nothing is drawn. |
| `Linetype...` | | Draw figures in a linetype: every figure or one, continuous, dashed, centre or phantom, written as `linetype=` on the figure's call in the model. It changes how the figure is drawn and exported, not what an extrude or a revolve makes of it. Also on the right-click menu while sketching. At the Sketch toolbar's end, the Layer drop-down puts the figures drawn from then on on a layer, outline (the default), openings, glazing or other, for tracing a wall photo (item 1282), written as `layer=` on a chain's or a rectangle's `close()` or `end()`; the figure in hand keeps the layer it was begun on, circles, ellipses, slots and spline pieces stay on outline, and no point is moved by it. |
| `Construction...` | | Make figures construction, every figure or one chosen from a list, or back again when all of them were (item 1337): drawn dashed, kept to snap to and as Revolve's axis when a straight line, and never part of an extrude, a revolve or the model's profile. A figure still being drawn is finished first. A circle keeps its constraints either way (item 1349): a construction circle a constraint holds is written into the model as `constrained(..., construction=[...])`, solved with the rest and no part of the profile. A construction line set aside can be named by Pick Symmetric, Pick Point on Curve and Pick Coincident; turned back, it loses those constraints. |
| `Save Wall DXF...` | | With a sketch traced over View > Wall Photo, write it as `wall.dxf` into the saved project's wall folder (item 1276): each figure on its layer, every point exactly as traced, the dimensions you place in [the Save Wall DXF box](#the-save-wall-dxf-box) on the `dimensions` layer in the order you place them, and a note block, WALL_NOTE, of the photo's name, the reference rectangle's sizes, the check length with its difference and that only what lies in the wall's plane is true to scale; in millimetres. With no saved project, no squared photo or nothing traced it says so. See [Wall from Photo](wall-from-photo.md). |
| `Break` | | A tool, like Trim: each click splits the line, arc or curve there in two at that place, keeping both; a closed loop or a whole ellipse opens there instead. A circle, which one cut leaves whole, is refused. |
| `Project Edges` | | With a sketch open, draw each picked edge of a part, and the outline of each picked face, into the sketch where it falls on the sketch's plane (item 1455): pick them before starting the sketch, or between its figures. Each is a figure of its own, linked to its part: the model writes it as `.project('PART', edge=N)` or `face=N`, which reads the part again at every run, so when the part changes the lines follow it. A line stays a line and a circle or arc square to the plane an arc; any other curve is drawn through points. A projected figure is held whole: it is not dragged, trimmed, extended, offset or mirrored. An edge square to the plane, which falls on it as a point, is refused in a box. |
| `Point...` | | With a sketch open, put a point down from [the Sketch Point box](#the-sketch-point-box), at an x and y of the sketch's plane (item 1464). A point is a figure of its own that builds nothing: the model writes it as `.point((x, y))` on the sketch, `constrained(..., free_points=[...])` holds sketch points with its constraints (named `p0`, `p1` and so on, so `Coincident("2", "p0")` puts a corner on one), and `sketch.world_points()` gives them to `hole(..., world=...)` as its centres. Mirror copies a point; Trim, Break and Extend pass it by. |
| `Sketch Text...` | | With a sketch open, write a line of text into it from [the Sketch Text box](#the-sketch-text-box): the text, where its baseline starts, its height at the capitals and its turn in degrees (item 1464). The letters, in the bundled DejaVuSans, are faces of the sketch beside its loops, so Extrude... raises them and a cut of the extruded sketch engraves them; the model writes it as `.text('TEXT', (x, y), HEIGHT[, ANGLE])`. Model > Text... still puts letters straight onto a face of a part. |
| `Extend` | | A tool, like Trim (item 1348): while it is live the line or arc under the pointer lights up, and each click carries the open end nearer the click on to where it first meets another figure, a line straight on and an arc round its own circle; the rest of the figure stays. It stays live until another tool is chosen or Esc is pressed; a closed figure, a segment with no open end, a circle, and an end that would meet nothing say why in a box. |
| `Extrude...` | | Extrude the closed sketch by a height that is asked for. |
| `Extrude Options...` | | Every way to extrude in one box (item 1339): Make, Add a part or Cut from a part (the part chosen as Extrude Cut... chooses it); the Height; the Direction, One way, Symmetric (half each side of the sketch plane) or Both ways with its Depth the other way; Up to a face, one of the document's planar faces parallel to the sketch, nearest first, which sets the height to it; a Draft angle, the sides tapering inward as they leave the plane (one way only); and a Thin wall, its thickness and whether it stands inside, outside or both sides of each closed figure, an open figure of straight lines thickened half each side with square ends. The model line says only what was asked, as `extrude(10.0, symmetric=True)`, `extrude(10.0, draft=5.0)` or `extrude(10.0, thin=2.0, side="outside")`; a model can call those itself. |
| `Extrude Cut...` | | A pocket (item 1338): the closed figures cut from a part, Through all or To a depth asked for, against the sketch plane's normal, so into the part a face sketch was started on. The part is the one the sketch lies on, the only part there is, or one chosen from a list. The part changes in place, one Undo, and its line in model.py becomes `cut(its expression, the profile.extrude(-depth))`; Through all is written as the depth it reached. A cut the kernel cannot make, after one try at a looser tolerance, is said and changes nothing. |
| `Revolve Cut...` | | A groove (item 1338): the closed figures turned by the angle asked for about Revolve's axis, a centreline or the plane's x axis, and cut from the part as Extrude Cut... cuts. |
| `Revolve...` | | Revolve the closed sketch about an axis by an angle that is asked for. The axis is the sketch plane's own x axis, drawn in the view while the angle is asked. An outline with one straight side on the axis is turned into a solid with no hole; one that crosses the axis is refused, saying where: "the outline crosses the axis at (10, 0) and (0, 0)". |

A sketch click snaps to what is within a few pixels of it, trying in order:
a point already drawn, a straight segment's midpoint, an arc's or circle's
centre, the nearest place on a straight segment, the sketch plane's own axes,
and a grid whose spacing follows the zoom. A small mark at the pointer shows
the snap that would fire. Hold Alt to snap to nothing.

A point already drawn can be dragged with the left button: it snaps as a
click does, the constraints are solved again as it moves with every other
point held, and a drag they will not allow leaves it where it was. One drag
is one Undo. While a sketch is open, Delete (it reads Delete Segment) takes
away the segment under the cursor: a closed loop opens there, and an open
chain can lose either end segment. The picked parts are not touched.

The lines, arcs and circles a sketch's constraints fix in place and in size
are drawn in green (a brighter green in the dark theme) over the sketch's own
colour, so what is still free to move stands out (item 1336). The status bar
counts what is left: "Sketch: 4 points, 3 freedoms left", or "fully defined"
once nothing can move; a circle's rim point turning about its centre moves
nothing drawn and is not counted.

### Sheet Metal

The same three are on the Sheet Metal toolbar.

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Base Flange...` | | Make the closed sketch in hand, drawn with the line tool or as one rectangle with the rectangle tool, a sheet part: the outline a sheet's thickness thick, with each circle drawn wholly inside it cut through as a hole (an outline may hold arcs, as a slot's does, and one circle alone is a disc; no flange is bent on an arc, and the flat pattern keeps the arcs) and each rectangle drawn wholly inside it with the rectangle tool cut through as a cutout (`cutouts=` is written only when there are some), and each slot drawn wholly inside it with the slot tool cut through as a rounded slot, in any direction (`slots=` is written only when there are some). One dialog asks the material and a stocked gauge of it, or Custom and the thickness, the bend radius and the K-factor, each offered as it was last given; each number is checked as it is typed, the reason beside it, the view shows the plate faintly as it would be made, and OK, enabled only when it can be, writes a `base_flange` line into the model. |
| `Flange...` | | Bend a flange on an edge of the picked sheet part. One dialog holds every choice: the edge (edge n runs from corner n to corner n + 1), from its list or by clicking it in the view, where the free edges are highlighted and the ones with a flange already are drawn grey and cannot be chosen, and after the outline's edges the list offers the edges of each flange already there, the two ends of its leg and its free edge, named as "Edge 3 leg, start end, 114 mm" and "Edge 3 return, free edge, 194 mm", each clicked in the view as the outline's are and written into the model as `(3, 'start')` or `(3, 'free')`; the length, and whether it runs to the leg or to the outside mould line (`length_from="outside"` is written only then); the angle (180 for an open hem); up or down; the flange's own bend radius (offered as the sheet's; `bend_radius=` is written only when it differs); how far in from the edge's start and end it begins and stops (0 for the full edge); whether to cut a bend relief slot beside each inset end; its return length, a second 90 degree bend at the leg's end and a return leg that long (0 for none; `return_length=` is written only when it is above 0); the holes through its leg, as one line `u, v, d; u, v, d` (u along the edge, v out from the bend, d the diameter; empty for none; `holes=` is written only when there are some); and the cutouts through its leg, as one line `u, v, w, h; u, v, w, h` (the centre's u and v as a hole's, w along the edge and h along the leg; empty for none; `cutouts=` is written only when there are some), and the rounded slots through its leg, as one line `u1, v1, u2, v2, w; ...` (the centres of each slot's two round ends, u and v as a hole's, and its width, in any direction; empty for none; `slots=` is written only when there are some; a line that is not groups of five numbers, or a slot that reaches the bend or meets a hole, keeps OK grey with its reason). Beside the fields a cross-section diagram shows what each means, the element of the field in focus highlighted. Each value is checked as it is typed, the reason beside its field; the view shows the flanged part faintly as it would be made; and OK is enabled only once it can be made, so nothing is refused after it. OK wraps the part's line in the model in `flange`, one undo entry. |
| `Export Flat Pattern...` | | Write the picked sheet part's flat pattern as a DXF for a laser or a plasma table: the outline on layer CUT, the bend lines on BEND and each bend's label on NOTES, its number and its note, turned along its bend line and placed so that no two labels touch and none touches the outline; the blank's rectangle and its size on BLANK; and the bend table on BEND-TABLE, a row a bend with its angle, up or down, its radius, its allowance and how far its line lies from the blank's edge chosen in Settings > View, and an ORDER column left empty to be filled in by whoever bends the part. A shop's export profile writes the flat its own way, without these. The save dialog offers DXF and SVG: a name ending .svg is written as an SVG, with the bend lines dashed, and any other as a DXF, as `dxcad flat --output` does. |
| `Show Flat Pattern` | `Ctrl+Shift+F` | Switch the view between Formed and Flat, the toggle staying pressed while Flat is shown; it is on the view's right-click menu too. Flat draws the picked sheet part as its flat alone, the other parts hidden and nothing of the formed part: the flat outline extruded by the sheet's thickness, every hole and cutout cut through it, flat on the XY plane, looked at straight down and fitted, with each bend's line and its label, turned along the line and clear of the others, the blank's rectangle drawn faintly with its size over it, and the bend table under it. Again, Formed puts the part, the other parts and the camera back as they were. It is a view, so the model, the parts and the undo history are unchanged, and the part is still counted once. Settings > View can show the formed part faintly behind the flat. |
| `Bend Table` | | On the Sheet Metal menu and the Sheet Metal Menu toolbar, not the Sheet Metal toolbar: show the picked sheet part's bend table in a box, one line per bend as `dxcad flat --bends` prints it, such as `bend 1: UP 90 R2, allowance 4.524 mm, length 50.000 mm`, or `No bends.` for a part with none. With no sheet part picked it is refused as Export Flat Pattern is. Changes nothing and adds no undo step. |

### Drawing

What is put on a drawing; off unless a drawing tab is in front.

| Action | Key | What it does |
|---|---|---|
| `Add View...` | | Put one more view on the drawing: Front, Top, Right, Left, Back, Bottom or Isometric, of the whole model or, where it has several parts, of one part or one sub-assembly of it. Once chosen the view follows the cursor over the sheet, and a click puts it there, at the drawing's scale, with its hidden lines and its label; `Esc` leaves it and adds nothing. A view projected from the front goes in line with the front view where the sheet has one: Top and Bottom above and below it, Right, Left and Back beside it, so only how far along that line is taken from the click; the Front and the Isometric go where they are clicked. Each add is one undo step, the file keeps it, and it is a view like any other: a click selects it, a drag moves it and Delete takes it off. Also on the sheet's right-click menu. |
| `Add Part Sheets...` | | Give parts of the drawing's model a sheet each. The model's sub-assemblies and parts are listed with a tick box each, none ticked; every ticked one gets a sheet of its own, on the drawing's sheet size and title block with the part's name, part number and material filled in, drawn alone in the sheet's four views: front, top, right and isometric. The sheets show as tabs along the bottom of the drawing, each named after its part, after the drawing's own sheet, which stays first; a click on a tab brings that sheet to the front, and every command of a drawing then works on it. They are made five at a time: after each five the window says which were made and asks whether to make the next, with `Next 5`, `Stop here`, which keeps those made, and `Cancel`, which takes every sheet of the run back. The sheets made are one undo step, and the drawing's file keeps them. A sheet metal part's sheet shows its flat pattern too, unless the box's tick "Show the flat pattern on sheet metal parts' sheets" is taken off: see `Add Flat Pattern View`. |
| `Add Blank Sheet` | | A sheet after the drawing's others with its frame and title block and nothing more: no part, no standard views and no parts list, so the model is never projected for it, and a drawing of a model with no parts can have one. It is on the drawing's size and title block and comes to the front; put views, tables, notes and pictures on it as on any sheet. Its PDF page and its DXF sheet are written with the others. One undo step (item 1522). |
| `Save Sheet as Template...` | | Keep the sheet in front as a named template in your own settings (item 1438): its size and orientation, its title block's template with the field values typed in it and where its texts were moved, its border, and the texts and multi-line texts placed on it outside every view. No views, tables or parts list are kept. A template of that name is replaced. The drawing is not changed, and no template is ever kept in a drawing. |
| `New Sheet from Template...` | | Pick one of your sheet templates ([The New Sheet from Template box](#the-new-sheet-from-template-box)) and Add Sheet: a blank sheet made from it goes after the drawing's others and comes to the front, on its size, orientation and title block with its field values, its texts where they were placed. One undo step. The box also renames and deletes templates (item 1438). |
| `Export Sheets as Images...` | | Every sheet of the drawing in front as a PNG picture in a folder ([The Export Sheets as Images box](#the-export-sheets-as-images-box)), at the dots to the inch typed: 150 to begin with, or 96, 150 or 300 picked from the list. Each picture is named `<drawing>-<N>.png`, the drawing's file name and the sheet's number as its tab is placed, and is drawn as `dxcad print --png` draws it, the same pixels. Pictures of those names already there are replaced only when you say so. Nothing in the drawing changes (item 2002). |
| `Add Sub-assembly Sheets` | | Give the drawing a sheet of each sub-assembly of its model and a modification sheet of each outsourced part or group the model works on (item 1413). A sub-assembly sheet is a part sheet of a made group, its tab named with its level, as "frame (level 1)", its parts list that group's own level: its parts, numbered as the drawing numbers its items, then each group inside it as one line. A modification sheet is of an outsourced part or group the model gives as supplied (`part(..., supplied=...)`) or welds a part to: the item as supplied is drawn thin, on the layer AS_SUPPLIED, and the work done on it, a hole, a cut, a part welded on, thick; its tab is named "NAME (level N, modification)". A sheet the drawing has already is not made again. One undo step; the drawing's file keeps them and the PDF and DXF carry them. See the manufacturing page's "Sub-assembly sheets and modification sheets". |
| `Parts List Layout...` | | The parts list of the sheet in front laid out for this drawing (see [The Parts List Layout box](#the-parts-list-layout-box)): each column's width in mm, the height of its text and of a row, and Wrap, which runs a cell longer than its column on to lines under it, the rows below moving down, on every sheet the list runs on to. One undo step (item 1527). |
| `Add Table...` | | A table kept in the drawing, on the sheet in front (see [The Add Table box](#the-add-table-box)): its cells typed or read from a CSV file, each column as wide as its longest cell, with a title and a header if asked, long cells wrapped onto further lines. It goes at the top left of the sheet's largest free area; it runs down to the bottom of the sheet's frame, then on in columns beside it, then onto a further sheet with the same frame and title block. It is picked, moved and deleted as an added view is. One undo step; the file keeps it, in drawing format 3, and the PDF and DXF carry it on the TABLE layer (item 1535). |
| `Add Flat Pattern View` | | Show the flat pattern of a sheet metal part on that part's sheet, one made by `Add Part Sheets...` before it showed them: a fifth view, FLAT PATTERN, the flat seen from above as `Show Flat Pattern` makes it, at the sheet's scale. Its bend lines are thin chain lines, each with its direction, angle and inside radius beside it ("UP 90 R1.5"), and its overall length and width are dimensioned in the sheet's style. On a part sheet's first layout (item 1651) the four views are packed as File > Drawing packs them, and the flat takes a scale of its own, the largest standard one no larger than theirs at which it fits the room they and the parts list leave, said under it ("FLAT PATTERN SCALE 1 : 20") where it differs from the title block's and kept with the sheet, and a bend note that would cross the outline or another note is drawn as its line's number, a BEND / NOTE table beside the flat saying the rest (item 1652); on a sheet made before, it goes where the sheet has room beside the four views, and where there is none the whole sheet takes the next smaller standard scale that makes room. A sheet whose scale is set keeps it, and a flat with no room for it in the views' area stands anywhere free in the frame, clear of the views and the parts list, and is left off, the sheet's warnings saying so, only where there is no such room (item 1656). The flat is dragged as a view is, one undo step, and the drawing's file keeps where it was put. An assembly of part files (`use()` and `place()`) gives each sheet metal part's sheet the flat its own file gives, a file saved before its placed parts' records were kept being run once to know them. The parts list, the bill and the mass count the part once. One undo step; the drawing's file keeps it, and the PDF and DXF exports carry it, its lines on VIEW_FLAT, FLAT_BENDS, FLAT_MARKS and FLAT_NOTES. On any other sheet the status bar says why nothing was added. |
| `Line` | | Draw a straight line on the drawing's sheet: click where it starts and where it ends. Each click is drawn to the nearest object snap of the kinds ticked (`Object Snaps`), and with `Ortho` or `Polar` on the line runs across or up the sheet; a green line follows the pointer from the first point, and `Esc` takes the first point back, or with none ends the command. The line is drawn in the drawing's line type, chosen under Line type in Drawing properties: thin, thick (printed as a view's visible edges), centre (long dash and short) or hidden (dashed). Right-click a line for its own Line Type, and for Attach to View, which makes a line drawn over a view move with the view when it is dragged or rescaled, or Detach from View, which leaves it where it is on the sheet. A click selects a line, its points show as handles to drag, and Delete takes it off. Each change is one undo step, the drawing's file keeps the lines, and the PDF and DXF exports carry them on their own layers: LINES, LINES_THICK, LINES_CENTRE and LINES_HIDDEN. |
| `Polyline` | | Draw lines through several points on the drawing's sheet: click each point, then press `Enter` to finish, with two points or more. The points snap, and follow `Ortho`, as `Line`'s do; `Esc` takes the last point back, or with none ends the command. The polyline is one line of the drawing's line type, and everything said of `Line` holds for it. |
| `Circle` | | Draw a circle on the drawing's sheet: click its centre, then a point on it. Each click snaps as `Line`'s do. It is drawn in the drawing's line type, kept in the drawing file, and written to a DXF as a CIRCLE on the line type's layer. |
| `Arc` | | Draw an arc through three points: click where it starts, a point it goes through and where it ends. A DXF has it as an ARC. |
| `Centre Arc` | | Draw an arc about a centre: click the centre, where it starts and where it ends; it runs anticlockwise from its start at the start's distance from the centre. A DXF has it as an ARC. |
| `Rectangle` | | Draw a rectangle square to the sheet: click one corner, then the opposite one. A DXF has it as a closed LWPOLYLINE. |
| `Text...` | | Put a line of text on the sheet: click where it starts, then type it. It is lettered in the drawing's font and text height (Drawing properties), and a DXF has it as a TEXT. |
| `Leader...` | | Draw a leader: click where its arrowhead points, then each point after it, the last where its text goes, press `Enter` and type the text. A DXF has its line as an LWPOLYLINE, its arrowhead as a filled HATCH and its words as a TEXT. |
| `Multiline Text...` | | Put lines of text on the sheet: click where the first line starts, then type the lines in the box, the buttons inserting the drafting symbols (diameter, plus/minus, degree, square, centreline) and a stacked fraction where the cursor is, and pick the text style. Each line is lettered under the one before; a DXF has it as one MTEXT in its style, the symbols as `%%c`, `%%p`, `%%d` or `\U+` codes and the fraction as `\S1/2;`. |
| `Trim` | | Click the piece of a line or polyline drawn by hand to cut away: it goes from the click to the nearest places on each side where another line, polyline, rectangle, circle, arc or leader drawn by hand crosses it, or to its end. One undo step. |
| `Offset...` | | Type a distance, click a line, polyline, circle, arc or rectangle drawn by hand, then the side to put its copy on: the copy is that far from it, a polyline's corners mitred, a circle or an arc about the same centre. One undo step. |
| `Move` | | Move what is drawn by hand on the sheet: click each line, polyline, circle, arc, rectangle, text or leader to move (a second click lets one go; what is selected is picked already) and press `Enter`, then click the base point and where it goes, or type a distance, press `Enter` and click the way it goes. Clicks snap as `Line`'s do and follow `Ortho`. Views, dimensions and annotations are never moved. One undo step; the drawing file and the DXF keep it where it went. |
| `Copy` | | As `Move`, but the originals stay and the copies are added. |
| `Rotate` | | Turn what is drawn by hand: pick it as for `Move` and press `Enter`, click the centre, then a point at the angle (measured anticlockwise from across the sheet), or type the degrees, press `Enter` and click. A rectangle turned to anything but a right angle becomes the closed polyline of its corners; a text turns with it. One undo step. |
| `Scale...` | | Scale what is drawn by hand about a base point: pick it as for `Move`, press `Enter`, click the base point and type the factor. Circles, arcs and texts' heights scale with it. One undo step. |
| `Mirror` | | Mirror what is drawn by hand about a line: pick it as for `Move`, press `Enter`, click two points on the mirror line, then answer whether the originals go (No keeps them). A text's start is mirrored but its letters never read backwards. One undo step. |
| `Array...` | | Copy what is drawn by hand in rows and columns or round a centre: pick it as for `Move` and press `Enter`; in the box choose Rectangular, with its rows, columns and their spacing up and across the sheet, or Polar, with its places (the original among them) and the angle between copies, then click the polar array's centre. Each copy is turned with its place. One undo step. |
| `Join` | | Join lines, polylines and arcs drawn by hand that meet end to end into one polyline: click each (a second click lets one go) and press `Enter`. Arcs become the polyline's arc pieces, kept in the DXF as an LWPOLYLINE's bulges; one that meets its own start is closed. Its length is theirs added up. One undo step. |
| `Extend` | | Carry a line, polyline or arc drawn by hand on to what else is drawn by hand: click it near the end to extend, then what it is to reach. A line goes on straight, an arc round its circle, to the first place it meets it. One undo step. |
| `Fillet...` | | Round where two lines drawn by hand meet: type the radius (0 for a sharp corner), then click each line on the side to keep. Both are cut, or carried on, to the arc's ends, and the arc is tangent to both. One undo step. |
| `Chamfer...` | | Cut across where two lines drawn by hand meet: give two distances back from the corner, or a distance along the first and the chamfer's angle to it, then click each line on the side to keep. Both are cut to the chamfer's ends and the chamfer line added. One undo step. |
| `Break` | | Break a line, polyline, arc or circle drawn by hand: click where it breaks, then a second point to cut the piece between them away (a circle's anticlockwise from the first to the second, leaving an arc), or press `Enter` to break it in two at the first. One undo step. |
| `Basic Linear Dimension` | | Place a dimension across or up between two points: click them, in a view or among what is drawn on the sheet (each click snaps to the nearest drawn point within reach), then where its line goes, above or below the points for across and beside them for up. Picked in a view, its value is the model's, to 0.001 mm, and it moves with the view; off the views it measures what is drawn at the sheet's scale. It is placed by hand only: nothing is dimensioned by itself (Drafting Pro's automatic dimensions, tolerances and tables are unchanged). A DXF has it as a DIMENSION. |
| `Basic Aligned Dimension` | | As `Basic Linear Dimension`, measured along the line through the two points. |
| `Basic Radius Dimension` | | Click on a circle or an arc of a view (its centre and radius are the model edge's) or one drawn on the sheet, then where the leader ends; it says R and the radius. |
| `Basic Diameter Dimension` | | As `Basic Radius Dimension`, saying the diameter after the diameter sign. |
| `Basic Angle Dimension` | | Click two straight lines, then where the arc goes: the angle between them, in degrees. |
| `Projected View` | | Put a view projected from another on the drawing: click the view to project from, a standard view or one added, then beside, above or below it where the new view goes. It looks from that side of its parent, in the drawing's angle of projection (`First Angle Projection`), is of what its parent is of, and is kept in line with it. |
| `Auxiliary View` | | Put a view looking straight at a flat face on the drawing: click the face in a view, then where its view goes. The face is drawn its true size, so a sloped face's lengths can be read off it. |
| `First Angle Projection` | | Tick to project the drawing's views in first angle, the view from the right drawn on the left of the view it is projected from and the view from above below it; unticked is third angle, as every drawing was before. It is the drawing's own setting, kept in its file, and decides where `Projected View` puts each view. |
| `Sheet Layer...` | | Make a layer of the sheet's own, or change one: its name (letters, digits, _ and -), its colour number (1 to 255, as a DXF's) and its line weight. Right-click a line, circle, arc, rectangle, text or leader drawn by hand and choose its `Layer` to put it on one, or back on its line type's. The layers are kept in the drawing file, and a DXF's layer table has each with its colour and weight. A view's own right-click menu also has `Centre Marks`, which marks its holes' centres, a view put on with `Add View...`, `Projected View` or `Auxiliary View` as much as one of the sheet's own. |
| `Text Style...` | | Make or change one of the drawing's text styles: its name, a font the core ships, its height in mm (0 for the drawing's text height), width factor and oblique angle, and whether new text is lettered in it. Text already in a style is drawn by it as changed; text keeps its style until its right-click Text Style changes it. A DXF names each style in its STYLE table, and each text names its style. One undo step. |
| `Ortho` | `F8` | Turn Ortho on or off: while it is on, each new segment of a `Line` or `Polyline`, and each point of a shape or an editing command after its first, runs across or up the sheet from the last, whichever is nearer the pointer. A point an object snap found is not moved. |
| `Object Snaps` | | Turn object snaps on or off; `F3` does the same while the sheet has the keyboard (elsewhere `F3` is Find Next). While a line, a shape or an editing command of the sheet waits for a click, the click is drawn to the nearest of the snaps ticked in the Snaps drop-down on the status bar, within 2 mm: Endpoint, Midpoint, Centre, Intersection, Perpendicular and Tangent (from the last point clicked), Quadrant and Nearest (taken only when nothing else is in reach), on what is drawn by hand and on the views' lines. Endpoint, Midpoint, Centre, Intersection and Quadrant are ticked at first. The point under the pointer is marked with its kind's glyph and named on the status bar. Off, a click is where it is. |
| `Polar` | `F10` | Turn Polar on or off: while it is on, each new point of a line, a shape or an editing command is held to the nearest multiple of the polar angle from the last point, as far along it as the pointer is. Polar and `Ortho` are one or the other; a point an object snap found, or a value typed, is not moved. |
| `Polar Angle...` | | Type the angle Polar holds to, in degrees: 15 at first. |

While a released drawing is in front, the Drawing menu ends with
`Start Revision`. A released drawing is one an add-on's command released at a
revision: its views, annotations and title block refuse every edit, and its
views stay as released while the model changes. Drawing > Start Revision keeps
the released drawing as a copy beside it and makes the drawing the next
revision, editable and drawn from the model again, in one undo step. See
Released drawings.

### Project

The saved project checked against the state the user accepted (item 1267).
Both commands work on the saved file, so a project with edits not saved is
asked to be saved first. Nothing in the project is changed.

| Action | Key | What it does |
|---|---|---|
| `Accept as Reference` | | Rebuild every part of the saved project and keep, for each by name, its volume, area, mass, centre of mass, bounding box, counts of faces, edges and holes, whether it is a valid solid, and a small picture, with the date and DX-CAD's version, in the folder beside the project named after it with ` reference` on the end. The whole reference is replaced; a `tolerance.json` there, the user's own, is kept. |
| `Check Project` | | Rebuild every part of the saved project and report, in the output pane and in the folder beside it named after it with ` check` on the end (`report.txt`, `report.json` and `report.html`), the parts unchanged, the parts changed with each value's old and new figure, the parts added or removed and the parts that failed to build or are not valid solids; `report.html` shows each changed part's picture from the reference beside today's. A change counts when it is over the tolerance: 1e-6 relative for volume, area and mass and 1e-6 mm for positions and sizes, or what `tolerance.json` in the reference folder says, such as `{"relative": 1e-4, "length": 0.001}`. There is one report of every change and no per-change dismissing; when the changes are meant, `Accept as Reference` takes the whole new state. `dxcad check` does the same from a shell. |
| `Watch and Export...` | | Tick the formats to write and the files to watch in a box (see The Watch and Export box). While it is on, each time a ticked file changes and has settled for a second, the saved project is rebuilt, every solid is checked, and the ticked formats are written into a new folder beside the project, named after it with ` exports` on the end, then the date and the time to the minute (`bracket exports/2026-11-24 2105`), with a `report.txt` saying what changed, what was written and any failure in words. Earlier folders are never changed; a model that fails or a part that is not a valid solid writes only the report. It never changes the design. Opened again, the box stops it. `dxcad watch` does the same with no window. |
| `Build Family...` | | A part family from a table (see The Build Family box): pick a part's script and a CSV table whose columns name the script's values (its top-level `NAME = value` lines, as the Parameters dock reads them), with a `name` column, one row a member, and tick the formats. Each row's values are written into the script, held to each value's own range, and the part is built, every solid checked, and the formats written into a folder beside the saved project named after it with ` family` on the end, one folder a row under its name, with a `report.txt` saying what was built and, by their line, which rows failed and why; a row that fails leaves the others to build. The status bar says how many were built, and the report goes into the output pane. Values only: a cell holding a formula fails its row. Neither the design nor the script is changed. `dxcad family` does the same with no window (item 1270). |

### Tools

The macro recorder (item 1271). A macro is plain Python of DX-CAD's own commands,
written as you work and edited and run as any script. Nothing of the mouse, the
keys or the time is kept.

| Action | Key | What it does |
|---|---|---|
| `Record Macro...` | | Name a `.py` file and start recording into it. From then on each command a box completes, such as Box..., Hole..., Fillet..., Text... or Rotate..., is written there as the part() line it writes into the model, in the order you do them: a part made is `plate = make_box(40.0, 30.0, 10.0)`, and a part changed is its new expression with the old one standing as its name, `plate = hole(plate, ...)`, `plate = fillet_all(plate, 1.0)`. A part the recording had not met is first read in as it stood. After the lines, `part('plate', plate)` registers each part they made or changed, so the file runs as a model. The file is written after every command. Undo is not taken out of a recording: edit the file. Typing in the model pane and running it is not recorded, and a command that writes no part() line, such as Mate..., writes nothing. |
| `Stop Recording` | | End the recording and write the file; the status bar says how many lines of commands it holds. |
| `Run Macro...` | | Pick a `.py` file and run it as any script is run: its text becomes the model and is run, one step for Undo; a script that fails leaves the model as it was. To change a macro, open it in any editor, or bring it into the model pane with File > Import Script. |
| `Check Manufacturing Process...` | | Check the model in front against its own fasteners, lifting points, connections and the ops of its assembly sequence (see manufacturing.md), as `dxcad video check` does, and list each finding in a box (see The Check Manufacturing Process box): a fastener clamping one part, a clamped part fitted after the op that runs the fastener, a sling on a point that is no lifting point of the lift's parts, a test's connection not there while it runs, and parts an op brings in overlapping parts already in place. A finding says what is wrong, never what to change. The status bar says how many (item 1360). |
| `Manufacturing Video...` | | Make the manufacturing video of the model in front, as `dxcad video update` does (see manufacturing.md), in a guided box (see The Manufacturing Video box): the steps, how it looks, and Make it, with Back and Next. The process is checked first under a bar with Cancel; a finding is said on its step's row and goes no further. A model with no steps, not trusted, or not saved is told so with the button that puts it right. The video is made from video.yaml beside the saved project: where there is none, a starting one is written; where there is one, it is kept as you left it, with a segment added for each record no segment names. Make Video draws the frames under a bar with Cancel and writes the MP4, or a GIF where this machine cannot write MP4. Cancel leaves no video, and video.yaml with only what the box changed: the steps' order, the title and the end text (items 1372 and 2034). |
| `Manufacturing Video Panel` | | Open the Manufacturing Video panel in a dock along the bottom (see The Manufacturing Video panel): the saved project's video.yaml, its segments on a timeline bar each as wide as its frames, and after each run the frames the model's change made stale since the last video, marked on the bar with their reasons, as `dxcad video plan` gives them. Its Check, Update preview, Update final and Publish run Check Manufacturing Process, the update of Manufacturing Video... to its Save as file at its size, and `dxcad video publish`; before an update or a publish draws anything, the panel says the checks' result, how many frames are to be drawn and about how long it takes (item 1379). Check's findings are listed in the panel, each row zooming the 3D view to its record (item 1380). Add a shot puts a close-up, a lift shot or an op's segment of your own into video.yaml (item 1381). |

### Window

How the open documents are laid out (item 681). The window opens them as the
last window left them.

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Tile` | | Show every open document at once, as inner windows side by side filling the window, each with its own 3D view of its own parts, its own minimise, maximise and close buttons, and its file name as its title. A click on one brings its document to the front, and the Parts, History and other docks follow it; its cross closes it as its tab's does, asking to save it first when it has changes; maximising it goes back to tabs. The same button, a rectangle split in two, is at the right of the tabs. |
| `Cascade` | | The open documents as inner windows, as Tile, overlapping from the top left. |
| `Tabs` | | Back to one tab per document, the one in front filling the window. The default. |

### Drafting Pro

Drafting Pro is a paid add-on (item 742). Until it is installed, its commands are listed here in italics with a padlock, each named with the add-on's name; command search finds them too. Once it is installed, enabled or disabled, its own menu is the only Drafting Pro menu and none of these is listed (item 901): it counts as installed when a plugin named Drafting Pro, or from the dxcad-drafting-pro distribution, is there. What a listed command's panel says depends on where your licence stands: during your 30-day trial, the add-on is free, so the panel says "Free during your trial": download Drafting Pro and install it with Help > Add-ons > Install from File, with a Download button, and Help > Add-ons says the same. After the lock day, unless a licence names it, the panel gives its price and a Buy link.

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Dimensions - Drafting Pro` | | Place dimensions on a drawing's views by picking edges and points. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Balloons - Drafting Pro` | | Number the parts on a drawing with balloons that match its parts list. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Hole tables - Drafting Pro` | | List a view's holes in a table, with their positions and sizes. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Tolerances - Drafting Pro` | | Give a dimension its limits or fits. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `GD&T frames and datums - Drafting Pro` | | Add geometric tolerance frames and datum symbols. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Surface texture and weld symbols - Drafting Pro` | | Add surface texture and weld symbols to a drawing. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Revision table and notes - Drafting Pro` | | Keep a drawing's revisions in a table, and its general notes. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Automatic dimensioning and ballooning - Drafting Pro` | | Dimension and balloon a drawing's views in one step. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Section view - Drafting Pro` | | A drawing view cut along a line through the part. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Detail view - Drafting Pro` | | An enlarged view of part of another view. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Shaded view - Drafting Pro` | | A drawing view shaded as the 3D view shows the part. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |
| `Exploded view - Drafting Pro` | | A drawing view of an assembly with its parts drawn apart. Greyed: it opens a panel saying what Drafting Pro adds, and how to get it, and runs nothing. |

### Fabrication

Fabrication is a paid add-on (item 742). Until it is installed, its commands are listed here in italics with a padlock, each named with the add-on's name; command search finds them too. Once it is installed, enabled or disabled, its own menu is the only Fabrication menu and none of these is listed (item 901): it counts as installed when a plugin named Fabrication, or from the dxcad-fabrication distribution, is there. What a listed command's panel says depends on where your licence stands: during your 30-day trial, the add-on is free, so the panel says "Free during your trial": download Fabrication and install it with Help > Add-ons > Install from File, with a Download button, and Help > Add-ons says the same. After the lock day, unless a licence names it, the panel gives its price and a Buy link.

| Action | Shortcut | What it does |
| --- | --- | --- |
| `Shape library - Fabrication` | | Ready-made sheet-metal shapes, sized from a few numbers. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Cones - Fabrication` | | A sheet-metal cone or frustum, and its flat. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Transitions - Fabrication` | | Square-to-round and other transitions, and their flats. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Elbows - Fabrication` | | Segmented elbows for ducts and pipes, and their flats. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Branches - Fabrication` | | Tees and branches where two ducts meet, and their flats. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Weldments - Fabrication` | | Frames of structural members, cut and listed. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Nesting - Fabrication` | | Lay the flats out on sheets of stock with as little waste as fits. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Bend allowance tables - Fabrication` | | A shop's own bend allowances by material, thickness and tool. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |
| `Calibration wizard - Fabrication` | | Work out a press brake's K-factors from test bends. Greyed: it opens a panel saying what Fabrication adds, and how to get it, and runs nothing. |

### Help

| Action | Shortcut | What it does |
| --- | --- | --- |
| `User Guide` | | Open this guide inside DX-CAD, in a help window of its own, at its first page. The pages are the ones DX-CAD was installed with, so it opens with no network. |
| `Help on This` | `F1` | Open the guide at the topic of what you are at: the dialog that is open, the command a menu has highlighted or the toolbar button under the pointer, the command being carried out, or the panel the focus is in; see [The help window](#the-help-window). With none of those it opens the first page. |
| `Tour` | | Show the first-run tour again: three short steps, each with one picture and `Next` (open or make a part; make a drawing of it; export it), with `Skip` at every step. The tour shows by itself once, at DX-CAD's first start, and never again once done or skipped. |
| `Licence...` | | Where this install's licence stands: free for 30 days from this install's first start, then a licence; editing locks at 23:59 UK time on the trial's last day (from 30 days before, the notice "Your 30-day trial ends on DATE", also shown at start 30 and 14 days before). While on trial the days left are always in sight: in the title bar ("DX-CAD (Trial: 23 days left)") and on the start page, with `Buy...` (the site's pricing page, in your browser) and `Enter licence...` (this box) beside them. At 7, 3 and 1 days left, the first time DX-CAD starts on or after that day, a prompt says the days left, the trial's last day, what happens at its end (editing and saving lock; opening, viewing and exporting stay free) and each paid add-on's trial in the same words ("Fabrication trial: 7 days left"), with `Buy...`, `Enter licence...` and `Later`; once each, and never once licensed. Nothing about the trial is sent anywhere. An install first started under 0.1.0 keeps until 23:59 UK time on 15 November 2026, if that is later than its 30 days. The paid add-ons, Fabrication, Drafting Pro and Architecture, are free through the trial while no licence key is held, and lock with editing on the lock day; the line under the status names them and the day, as the notices do. Type a key (DXC-XXXXX-XXXXX-XXXXX-XXXXX) and press Activate, or sign in with your email: type the address the licence was bought with, press Send code, type the six digits from the email and press Sign in (one licence activates at once; several are listed to choose from); Deactivate gives the seat back for another computer; Refresh asks the licence service now for the licence's latest end date and products. An activated licence works offline for up to 14 days, never past the licence's end date. With no trial or licence, every file still opens, shows and exports, and only editing and saving are locked. The box shows the install id the licence service counts a seat by. |
| `Add-ons...` | | List every installed plugin with its version, publisher, licence state and whether it is enabled, then its Plugin API, Help and State columns as `dxcad doctor --addons` prints them ("13 of 16", the help page, "loaded"; "not loaded" for an add-on installed since DX-CAD started). Copy puts the same table `dxcad doctor --addons` prints on the clipboard for a support mail. Install from File... takes a plugin wheel (.whl), checks it is a DX-CAD plugin for this platform and plugin API, refusing it with the reason if not, and installs it into DX-CAD's own add-ons folder; Disable keeps the plugin picked installed but not loaded, Enable loads it again, and Remove uninstalls it. Each change takes effect when DX-CAD is restarted. `dxcad addons` does the same from the command line. While your trial makes Fabrication or Drafting Pro free and it is not installed, a line over the list says so, "Free during your trial: download Fabrication and install it with Help > Add-ons > Install from File.", with a Download button for each. While on trial, each paid add-on the trial makes free is said in the trial's words over the list ("Fabrication trial: 23 days left"), with `Buy...` and `Enter licence...` beside them. |
| `Licences...` | | Show THIRD-PARTY-NOTICES.md as this copy of DX-CAD ships it: every library it runs on with its version and licence, and the LGPL texts in full. |
| `Keyboard Shortcuts` | | A table of every action that has a shortcut, by menu, action and keys, read from the window's own actions, with a box to search it. The same table is under [Keyboard shortcuts](#keyboard-shortcuts) below, as DX-CAD ships it. Double-click a row and press the keys to change that action's shortcut, at once (item 1576); keys another action has are refused, the box naming that action. Reset Row gives the picked row its built-in keys again and Reset All every action. Your shortcuts are kept in your settings and used from then on ([The Keyboard Shortcuts box](#the-keyboard-shortcuts-box)). |
| `Search Commands...` | `Ctrl+K` | A box over every command that can be used now: each word typed narrows the list to the commands whose name holds it, or another name it commonly goes by (Base Flange/Tab, Edge Flange, Hem, Miter Flange, Flat Pattern, Flatten, Mate, SmartMates, Exploded View, Bill of Materials), and Enter or a double click runs the one picked. Those commands' tooltips say the other names too ("Also called: ..."). |
| `Open Log Folder` | | Open the folder DX-CAD's log is kept in, `DX-CAD\logs` under your local app data on Windows. The log holds the version, the platform, each action and each refusal, and any error in full, in five files of up to 1 MB; nothing in it is sent anywhere. |
| `Copy Support Report` | | Put the support report on the clipboard, the text `dxcad doctor --report` prints, for a bug report: the versions of DX-CAD, Python, OCCT and Qt, the OS, the OpenGL renderer and version, where the settings and the log are kept, the plugins and their state, the theme and the log's last 50 lines. Your own folder is written as `~`, and nothing personal is in it. |
| `Connect Claude Desktop` | | What the start page's Connect Claude Desktop does, with a file open too: link Claude Desktop to this copy of DX-CAD, and say what was done on the status bar, with `Restart Claude Desktop now` beside it once it has linked. While a document is open the same button sits at the status bar's right. Greyed, its tip saying why, once the trial has ended with no licence; not there at all where your organisation's policy turns the AI connection off. |
| `Check for Updates` | | Ask GitHub for DX-CAD's latest release and say either "DX-CAD is up to date" or "Version X is available", with a link to the release. Offline, or on any error, the status bar says it could not check. Nothing is sent but the request itself. Settings > Updates > Check for updates at start, on as shipped, asks as the window opens (one request to github.io for latest.json, with no identifier) and says only a newer release, in the status bar; with no network it says nothing and the window does not wait. Untick it there to switch it off. |
| `About DX-CAD` | | Say which version of DX-CAD this is and the commit it was built from, the Python, OCCT (cadquery-ocp) and Qt it runs on, and the platform; the licence (the DX-CAD EULA, free for 30 days from first start, then a licence, with opening, viewing and exporting free; the SDK under Apache 2.0), with a link to the third-party notices; the patent line and Designmatix Ltd; and links to the website, these docs and the issues. Copy puts the version lines on the clipboard for a bug report: the same lines `dxcad --version --verbose` prints. |

Every 5 minutes, and each time a model is run, every tab with changes that
are not saved is kept in a recovery folder (`DX-CAD\recovery` under your
local app data on Windows), one file per tab, gone once the tab is saved or
closed. If DX-CAD did not close cleanly, the next start lists what was kept,
by name and time, with `Recover` (each opens as a tab with its changes; Run
builds it again), `Discard` and `Later`. How often is a setting, under
Recovery in the Settings dialog; 0 switches it off.

When something goes wrong that DX-CAD did not expect, it writes the whole
story to the log and shows a box with one line saying what happened and
three buttons: `Copy Details` puts the version, the platform and the error in
full on the clipboard, for a bug report; `Open Log Folder` opens the log; and
`Continue` closes the box, and the window carries on.

## The help window

Help > User Guide opens this guide in a window of DX-CAD's own, at its first
page. `F1` opens it at the topic of what you are at, looked for in this
order: the dialog that is open; the command a menu has highlighted, or the
toolbar button under the pointer; the command being carried out (the sketch
tool that is live, a part being moved, a view being placed on a drawing,
Zoom Window waiting for its rectangle, a section view); the panel the focus
is in; and, with none of those, the first page. Every dialog of DX-CAD's own
has a `?` button beside its other buttons that opens the same topic as `F1`
does there. An add-on's dialogs are the add-on's own and have none.

In the help window, Back and Forward go through the pages looked at, Start
goes to the first page, and a link opens the page it names; a link to a web
address opens in your browser. The box at the top searches the topics, every
heading of the guide and every command by the words typed, and Enter or a
click opens the one picked. The window takes the light or the dark theme
with the view, and it stays open while a dialog is.

A command that is carried out in steps has them at the top of its topic, a
line each. Asked for while the command is under way, with `F1` or `?`, the
help says which step you are on, marked, and the steps left: a line being
drawn, a part being moved, a view being placed, a rectangle being dragged for
Zoom Window. The commands a new user meets first also have a short
animation of the command carried out on an example, shown above the page: it
plays as the topic opens and goes round until Pause is pressed, and Play
starts it again.

## The panels

What each part of the window is, which is where `F1` lands with the focus in
it.

### The 3D view

The document's parts, drawn by the OpenCASCADE viewer. A left drag orbits,
a middle drag pans and the wheel zooms at the pointer; a click picks the
part, face or edge under it, and Ctrl+click adds one to what is picked.
File > Settings > Controls can make the middle button orbit instead.
On a laptop's touchpad (item 1563), under every preset, a two-finger scroll
pans and a pinch zooms about the pointer; View > Controls > Touchpad makes a
one-finger drag orbit, Shift+drag pan and Ctrl+drag zoom. With the view
focused the arrows pan, Alt+arrows orbit, and Ctrl+Up and Ctrl+Down, or +
and -, zoom. The view's right-click menu has the
commands that act on what is picked. Fit, the seven views and the display
modes are under View and on the View and Display toolbars.

### The drawing sheet

A drawing tab shows its sheet in the view's place: the views, their sizes
and labels, the title block and the parts list. A click selects a view and a
drag moves it; the wheel zooms at the pointer and a middle drag pans, a
touchpad's two-finger scroll pans and a pinch zooms at the pointer, and
View > Fit Sheet shows the whole sheet again. A right-click on a view or on
the sheet has what can be changed there. With several sheets, the tabs along
the bottom choose the one shown.

A view may be turned a quarter turn at a time about its own centre, which
stays where it is: Rotate 90 Anticlockwise and Rotate 90 Clockwise on the
view's right-click menu, or Rotation in Drawing properties, 0, 90, 180 or 270
degrees anticlockwise. Its lines, hidden lines, centre lines and sizes turn
with it; a size says what it said before, and the words and the view's label
stay level. Each turn is one undo step, and the drawing keeps it when saved.
A top or right view turned is no longer kept in line with the front, as one
unlocked; turning the front turns only the front.

Every text of the title block, a field's value and a cell's caption alike,
can be dragged to another place on the sheet, as a view is; only the text
dragged moves while the pointer does. Each drag is one undo step, the drawing
keeps how far each text was moved when saved, and the sheet, the DXF and the
PDF draw it there. Reset Text Positions, on the title block's right-click
menu, puts every text back where the template has it, as one undo step.

### The Parts list

The Parts dock, on the left: the document's parts in the model's order, a
sub-assembly's parts under it. A click on a row picks the part and puts the
model pane on its line, and the eye beside a row hides or shows the part.
Under the list are the picked part's properties: its name, volume, size,
material, mass and colour. View > Parts shows or hides the dock.

### The History list

The History tab beside Parts: every edit the undo history holds, oldest
first, the current one marked. A click on an earlier entry undoes back to
it, and on a later one redoes to it. View > History shows or hides it.

### The Feature Tree

Each part in the order the model builds it and, beneath it, its features,
its sketches and its mates. A click on a row picks the part and puts the
model pane on that row's line. Nothing in the tree is dragged or
re-ordered. View > Feature Tree opens and closes it. A double click on a
flange's row, or Edit Flange... on its right-click menu, opens
[the Flange dialog](#the-flange-dialog) on that flange. A mate's row has
Edit Mate... and Delete Mate on its right-click menu, and a double click on
it opens [the Edit Mate box](#the-edit-mate-box); neither moves a row.

### The Parameters form

The model's named values as a form (View > Parameters). Each top-level
`NAME = value` line of the model pane is a field, under the model's own
comment headings; the comment on its line gives its unit, its range
(`# mm, 1200..4000`) or its choices (`# paint | galvanised | powder`, or
`# "flat" or "pitched"`). A unit word anywhere in the comment is the
value's, unless it follows another number (`# under the 4 mm lid` is the
lid's); a range counts in brackets of its own, `(1..17)`, or as a clause of
its own, never inside a sentence; choices may be named on the indented
comment lines just below the value. A tuple of numbers is a field per
member, `X_DOOR[0]` and `X_DOOR[1]`, and `A, B = 80, 50` a field per name.
Private names (a leading underscore), names DX-CAD gives every model, and
tables holding text are left out. Type a value and press Enter, tick a box or pick
a choice: only that value is written into the model, the model is rebuilt,
and one Undo takes both back. A value out of its range, or not a number
where one is wanted, is refused at the top of the form and on the status
bar, and nothing changes. A value worked out from others is shown with its
expression and cannot be typed into: change the values it is made from.
The form holds no rules between values: it is the model's own values,
nothing more. An agent reads and sets the same values with the
`get_parameters` and `set_parameter` tools.

### The output pane

Under the model pane: what the last run printed, and what a command
refused and why. View > Output shows or hides it.

### The Assistant

The Assistant dock, along the bottom of the view: type a request and the
steps taken to build or change the document show in the chat, each one
written into the model and one Undo. Stop ends a turn. View > Assistant, or
`Ctrl+Shift+A`, shows or hides it, and File > Settings > Assistant chooses
the provider and its model.

Each request carries model.py whole, as far as the provider has room for
it: 200,000 characters to Claude (your own Anthropic key or the DX-CAD
account), 100,000 to OpenAI, Azure OpenAI and Gemini, and 24,000 to an
OpenAI-compatible endpoint, or two characters for each token of its Context
size (tokens) in Settings > Assistant where you give it. A longer script is
cut at the end of a line, and the request says after which line it was cut.

### Drawing properties

While a drawing tab is in front, the left dock shows the sheet's size, its
Title Block..., the parts list's columns and, for the view clicked on the
sheet, its label, its scale and its hidden lines.

A new view's hidden lines are off: tick Hidden lines to show that view's, a
view Add View put there as much as one of the sheet's four. Leave out small
parts, with a size in mm, leaves the parts whose largest size is under it
out of that view's lines only; the other views, the view's sizes and the
parts list are as they were.

A new drawing's centre marks, the two centre lines across each hole a view
sees round, are off, unless its model calls `centre_marks(True)`. Centre
marks under the sheet turns them on or off for the whole drawing, and Centre
marks under the view clicked for that view alone, over the drawing's; each
is one undo entry and the .dxcdrg keeps both. A drawing saved before them
opens with them on.

Line type is the type Drawing > Line and Polyline draw with: Thin, Thick,
Centre or Hidden. The drawing's file keeps it, and a change is one undo
step; a line already drawn keeps its own type, changed on its right-click
menu.

Text height is the height the drawing letters in: Sheet's own, 2.5, 3.5, 5
or 7 mm. The views' labels, the title block's fields, the dimensions and an
add-on's annotations take it; the drawing's file keeps it, and a change is
one undo step.

Dimensions sets how the drawing's dimensions are drawn, each in the sheet's
millimetres: Arrow size (0.5 to 10), Text height (2.5, 3.5, 5 or 7, over the
drawing's), Text gap from the line (0.2 to 5), First line from the view and
Spacing between lines (2 to 40 each), and Extension line gap (0 to 5) and
overshoot (0 to 10). A field left empty is the sheet's own, which it shows
greyed; a value outside its range is refused in words on the status bar.
Each change is one undo step, the drawing's file keeps it and the DXF's
DXCAD dimension style carries it. The sheet's own sizes, hole callouts and
HOLES NOT DIMENSIONED note stand clear of the views' lines, by their text's
real height, and every dimension's text stands the gap off its line; a
dimension an add-on placed stays where it was put. Settings > Drawings holds
the style a new drawing starts with.

Make Dimensions Editable, on a view's right-click menu for that view or on
the sheet's for every view, makes the sheet's own sizes, hole callouts and
HOLES NOT DIMENSIONED note the drawing's own, where they stand and saying
what they said, as one undo step; the sheet then draws none of its own for
that view. Each is then selected by a click, moved by its handle, edited by a
double-click (a value typed over the one measured, which is marked as typed,
and a tolerance after it; an empty value gives the measured one back) and
taken off by Delete, one undo step each, nothing else on the sheet moving.
Their values are measured from the model whenever the sheet is drawn, so a
change of the model updates them; the drawing's file keeps them, and the PDF
and DXF carry them. A drawing never asked draws as it did.

### Large assemblies on a drawing

A drawing of a model of more than 100 parts (the number is in File >
Settings, under Drawings) asks once, as it is made: "This is a large
assembly. Lay it out for speed: one view per sheet, scaled to half the sheet
and centred, the parts list on a sheet of its own, hidden lines off?" Yes
makes a sheet each for the front, top, right and isometric views and one for
the parts list, as tabs along the bottom; No makes the usual sheet. Either
way each sheet is one like any other afterwards: its scale, its view's
place, its hidden lines and what it shows are changed as on any sheet, and a
view taken off is put back with Add View.

Only the sheet on screen is worked out; another is worked out when its tab
is shown. Export Drawing writes every sheet: a page each in a PDF, side by
side in a DXF.

A large view shows at once as its outline, every edge seen straight through,
and its lines, with what is hidden taken out, come in behind while the
window stays free; the status bar says how many views are still being worked
out.

Each view of a large assembly has a level of detail, picked on the bar
across the top of its sheet: Show: Outline, Sub-assemblies, Parts or Parts
and fasteners, the view's own marked. The bar is for the view selected, or
the front view when none is. Picking a level is one undo step and is kept in
the drawing's file; a new view starts at the level set in File > Settings,
under Drawings, and so does a view of a large assembly in a drawing file that
stores no level for it, as one saved before levels were. Outline draws the outermost edges of the whole model as the
view sees it; Sub-assemblies each top-level sub-assembly's own outline, one
behind another hidden where it is covered; Parts every part's lines but the
fasteners'; Parts and fasteners every part's. A part is a fastener by its
element type's category, else by a word of its name: bolt, screw, nut,
washer, stud, rivet and pin as shipped, edited in Settings under Drawings.

While a view of a large assembly is worked out, it shows the best that has
come in: every edge seen through at first, then the view's outline, then its
draft lines, worked out from the parts' meshes in seconds and marked in light
grey "Draft lines - exact lines on the way", and last its exact lines. The
bar says how far the work has come and which view it is on; Cancel stops it
and keeps what is drawn, and picking a level starts it again. An Outline or
Sub-assemblies view is worked out from the view's exact lines once they are
in, which can hold the window a few seconds on a very large model.

Draft lines are only ever on screen. File > Export Drawing... and the
API's drawing exports write exact lines, each view at its level: the outline
levels as the exact lines that bound the model or a sub-assembly. An export
started while a view is still a draft works its exact lines out first, with
its progress shown and Cancel, and Cancel writes nothing.

### The start page

Shown when nothing is open: New, Open, the recent files, the examples as
pictures (one click opens an example as a new unsaved tab) with any starter
projects your add-ons offer after them, a link to these docs and Connect
Claude Desktop. View > Start Page brings it back.

## The dialogs

One topic for each dialog of DX-CAD's own, which is where its `?` button
and `F1` open this guide. The command that opens each is under
[The menus](#the-menus).

### The About box

Help > About DX-CAD: the version and the commit it was built from, the
Python, OCCT and Qt it runs on, the platform, the licence and the links.
Copy puts the version lines on the clipboard for a bug report; Close shuts
the box.

### The Add-ons box

Help > Add-ons...: every installed plugin with its version, publisher,
licence state and whether it is enabled. Install from File... takes a plugin
wheel, Disable and Enable switch the one picked off and on, and Remove
uninstalls it. Each change takes effect when DX-CAD is started again. An
install or a removal also says so in a message box ("Installed NAME VERSION.
Restart DX-CAD to load it."), and until DX-CAD restarts the Version of an
add-on installed over another reads "VERSION (after restart)", since the one
running is still the old one.
The Plugin API, Help and State columns (item 1562) are the ones
`dxcad doctor --addons` prints: the plugin API the add-on asked for against
DX-CAD's ("13 of 16", "any", "disabled", or why it was skipped), its help
page ("help/head.md", or "none") and its state ("loaded", "disabled", or why
it was skipped). An add-on installed since DX-CAD started reads "not loaded"
in State and "-" in the other two. Copy, beside Install from File..., puts
that table, the lines doctor prints, on the clipboard for a support mail and
says "Copied N add-ons" under the list.
While your trial makes an add-on on sale free and it is
not installed, a line over the list says where to download it, with a
Download button; one installed, enabled or disabled, is never offered. It
counts as installed by its plugin's name or its distribution's, as its
menu does (item 901). Install from File... installs the wheel downloaded.

### The Animate box

View > Animate...: a short video of the model, from the view on screen, in
the window's theme. Pick one of the three choices, Explode and back, Turn
around or Build it up, or (item 1477) Assembly sequence, greyed where the
model writes no `sequence(...)`, which plays the model's own assembly sequence
step by step and offers the sequence's own length when chosen; tick and turn
while it moves for a turn as well (Turn around is a turn already); choose the Length, 3 to 30 seconds, the Size,
Video 720p (1280 x 720), Video 1080p (1920 x 1080), Square (1080 x 1080) or
Small GIF, and the Format. MP4 (H.264) is greyed, with the reason beside it,
where this machine has no H.264 encoder, and for Small GIF; a GIF is drawn at
most 800 pixels wide, 15 frames a second. Type a Title for a two-second card
with it at the start, or leave it empty for none; the title is not kept for
the next time. Build it up names each part as it arrives. Preview plays the animation small
in the box, looping, as it will be saved, and Stop or any change of choice
stops it. Save... closes the box, asks for the file and writes it under a bar
with Cancel; Cancel stops it part way and leaves no file. Close shuts the
box. The box keeps what it was last given for the next time. The three
recipes, the sizes and the formats, with a GIF of each, are in
[Animations](animate.md).

### The Render box

View > Render...: a photo-real still of the model, path traced, with soft
light, shadows and a quiet sky. Pick the Quality, Draft (quickest, grainy),
Good (a clean picture for most stills) or Final (the cleanest, about four
times as long as Good), with a line under it saying so; the View it is seen
from: Current view (the 3D view as it is now, its eye, target and lens), then
the project's named cameras by name, each exactly as saved (with none, a grey
line there says View > Save View as Camera... keeps one), then the seven
standard views, the choice kept for each project (a remembered camera since
removed opens at Current view, which the log says once); the Size, 800 x 600, 1280 x 720,
1920 x 1080 or Square 1080 x 1080; and the Exposure in stops, -4 to 4, each
stop twice as bright or half; and Remove the grain (denoise), ticked at
first, which smooths the grain a quick render leaves while keeping edges,
colours and shadows sharp; the Sky, Studio light at first, or Morning, Noon,
Afternoon or Evening sun, Dusk or Night, a clear sky that lights the model
and is drawn behind it; and an HDR picture, the path of a Radiance .hdr file
that does so in place of the sky, or empty for none; its ... button picks one
in a file dialog showing .hdr pictures. Every setting is a value, never a formula.
Render... closes the box, asks for the PNG and makes it under a bar that
counts the samples, with Cancel, which stops it and leaves no file. Close
shuts the box. The box keeps what it was last given for the next time. The
presets and what each does are in [Photo-real renders](render.md).
Materials... opens the Render Materials box. Blender program is where
blender.exe is (its ... button picks the program), if Blender is installed (DX-CAD neither ships nor downloads
it), empty for none; once it is set, Render in Blender (Cycles) renders the
same still in Blender, a program apart, under the same bar with Cancel
([Rendering in Blender](render.md#rendering-in-blender)).

Finishes, at the foot of the box, gives the model's colours real textures
from folders you have downloaded yourself (such as CC0 sets from Poly Haven;
DX-CAD downloads nothing). Its table has a row per colour the parts have, the
parts' names in the row's tip: the colour, a Texture folder typed or picked
with its ... button (a folder holding NAME_diff, NAME_nor_gl or NAME_nor_dx and
NAME_rough, .jpg or .png), one tile's side in mm and a sample of the colour
map. A part with a finish of its own keeps it; every other part takes its
colour's. Under the table, Ground plane under the model puts a square slab
just under the model's lowest point, with its own folder (grey without one),
tile and side (fit: three times the model's widest side). The table shows 15
rows before it scrolls. Closing the box keeps what is set with the project,
one undo step; a folder that holds no colour map is said on the status bar
and changes nothing, and a folder that has gone since is drawn in its maps'
average colour, which the log says. View > Render..., Render Set in Blender
and Render Pack all draw them.

### The Render Materials box

The Render box's Materials...: the finishes a part, or one of its faces,
can take in a render, one row each: Plaster, Limestone, the two marbles,
Brick, Oak, Walnut, Brushed steel, Glass, Roof tile, Grass, Gravel, Asphalt,
Paving, Water, Bark, Foliage, Soil, Lawn and Part's colour. Each row's Colour
("#RRGGBB"), Roughness (0 a mirror, 1 chalk) and Tile (mm), the side of one
tile of its texture on the part, is a value to change, kept the moment it is
changed and used by every render from then on; Part's colour takes its colour
from the part and has no tiles, so only its Roughness can change. A value out
of its range is not kept, and the line under the table says why. Grass and
Lawn also have Stripe (mm), one mown stripe's width or None, Stripe angle, and
Edge blades, short blades along the lawn's edges near a render's camera. Reset Row puts the row picked back as DX-CAD has it. Close
shuts the box. The library: [Photo-real renders](render.md#finishes).

New from folder..., under the table, makes a finish from a folder of texture
maps you have, such as a free CC0 set from Poly Haven: pictures named
NAME_diff (the colour), NAME_nor_gl or NAME_nor_dx (the normal map) and
NAME_rough (roughness), .jpg or .png, with or without their size after them
(NAME_diff_2k.jpg). Type the side of one tile in mm in the field beside it
first. The finish is called NAME, is kept in the project with its folder
(relative to the project where it can be), and is listed under the button.
A photo-real render draws its maps, and the .glb handed to Blender carries
them. If the folder is gone later, the render draws the finish in its maps'
average colour and the log says so once. Nothing is downloaded. A part is
given it as it is given any finish: by an add-on, `window.set_finish`, or an
assistant's `set_finish_folder`.

### The Render Set box

File > Render Set in Blender...: the project's render set, a row a picture,
in a table of Camera, Sky, Time, Date, Exposure, Quality, Size, Lamps and
Name. Add Row and Remove Row change the rows, which are kept in the project
file as one undo step. Folder is where the pictures and the contact sheet
go, picked with its ... button; Blender program is where blender.exe is,
with a ... button too. Tick Render
every row again to render even a row done before from the same model and
settings. Render starts Blender for every row in one go; Cancel shuts the
box and changes nothing. What each column takes is in
[Photo-real renders](render.md#render-sets).

### The Render Set bars

What Render in the Render Set box opens: a bar per row while Blender
renders, each saying waiting, its progress, done, skipped or failed. The
window stays free while it runs. Cancel stops Blender; once every row has
ended it becomes Close, and the line above it says how the set went and
where the contact sheet is.

### The Render Pack box

File > Render Pack...: the project's render pack. Stage stands at the top,
under the opening words: Render drafts or Render ticked at final (or
Walkthrough film, below). It opens at Render drafts unless the folder holds
drafts with ticks. Cameras is a drop-down of
ticks over the named cameras and the standard views: its list shows 15 at a
time under Select all and Clear, scrolling past them, and stays open while
you tick, so several are ticked in one go. Closed, it says what is ticked:
"No camera ticked: every named camera", the names of up to three, or "7 of 22
cameras"; none ticked is every named camera.
Lenses, mm, is a drop-down of ticks over 14, 18, 24, 28, 35, 50, 85 and 135
mm, "Each camera's own lens" with none ticked, and Another lens takes one more
of your own; Times of day is a drop-down of ticks over the seven times,
closed saying "noon, dusk", "5 of 7 times" or, with none ticked, "No time
ticked: the .hdr pictures, else the studio light"; Heights,
Dates and Skies are ticked; .hdr pictures takes files or folders separated by
semicolons: its ... button picks several .hdr files at once and Folder...
a folder of them; Exposures, stops, takes brackets such as -1, 0, 1; Depth of field
and Lamps are ticked on, off or both. At most is the limit the crossing is
thinned to, evenly. Struck out is a drop-down of ticks over the pictures the
pack would make, named as the drafts are, each one ticked left out, closed
saying "None struck out" or "3 struck out"; the field under it takes more
names, typed (a recipe of over 2000 pictures is not listed: type the names).
Draft size and Final size are each stage's, drop-downs of common sizes that
can still be typed as WIDTH x HEIGHT. Folder is where the stages go, picked with its
... button; Blender program is where blender.exe is, with a ... button too.
Drafts to render at final quality is a drop-down of ticks
over the drafts in the folder, ticked as their contact sheet's picked.txt
says: its list shows 15 at a time under Select all and Clear and stays open
while you tick, and closed it says "No draft ticked", the one ticked, or "7 of
48 drafts". Render with Stage at Final and no draft ticked says so, naming
this box, and lights it up. Tick Render every picture again to
render even a picture done before. Render keeps the recipe and starts Blender;
Cancel shuts the box and changes nothing. While Blender renders, the
Render Set bars show each picture. More in
[Photo-real renders](render.md#render-packs).
Stage's third choice, Walkthrough film, makes a film from the camera pairs
named such as "01-gates A" and "01-gates B", one shot each in name order
(item 1250). Its settings take input only then: Film quality (Preview or
Final), Frame rate (24, 25 or 30 frames a second), Seconds per shot, and
Speed in mm a second, "none" to use the seconds per shot. While Blender
renders, a bar per shot moves, a shot whose frames are all rendered before
saying reused; the film and its report go into a new dated folder under the
folder's walkthrough folder, and the status bar says where. More in
[Photo-real renders](render.md#walkthrough-films).

### The Save View as Camera box

View > Save View as Camera...: the 3D view as it is now, kept as a named
camera in the project (item 1236). Name is what Render Pack... and Render Set
in Blender... list it by; Save stays greyed until it has one. Eye height is
where the eye stands, in mm, filled from the view; Standing (1.6 m) puts it at
a standing person's eye. Keep verticals upright shifts the frame rather than
tilting the camera, as an architect's lens does; a camera looking straight
down or up keeps none. Lens is in mm on a full-frame camera, filled with the
lens that sees what the view sees across. Save keeps it as one undo step;
Cancel keeps nothing.

### The Cameras box

View > Cameras...: the project's named cameras, however they were made (this
window, an assistant's set_camera or an add-on). Go To, or a double-click,
looks through the camera picked; type a new name and click Rename to call it
that; Remove takes it away. Each change is one undo step (item 1236).

### The Selection Sets box

Select > Selection Sets...: the project's named selection sets, each with how
many parts it names, the parts themselves in its tooltip. Select, or a
double-click, selects the parts of the set picked that the model still makes,
the status bar saying how many it no longer does; type a new name and click
Rename to call it that; Delete takes it away. Each change is one undo step
(item 1575).

### The New Sheet from Template box

Drawing > New Sheet from Template...: your sheet templates, kept by Drawing >
Save Sheet as Template... (item 1438). The list shows 15 without scrolling and
grows with the box. Add Sheet, or a double-click, adds a sheet made from the
one picked to the drawing in front, as one undo step. Type a new name and
click Rename to call the template that; Delete takes it away. Both change
your settings at once. Cancel adds nothing.

### The Export Sheets as Images box

Drawing > Export Sheets as Images... (item 2002): the folder the pictures go
in, typed or picked with the "..." beside it, which opens in the folder typed
(the drawing's own folder to begin with), and the dots to the inch, from 10
to 1200, typed or picked from 96, 150 and 300. OK is only on with a folder
and a dots to the inch in range; it writes each sheet as
`<drawing>-<N>.png` there, making the folder if it is not there. Cancel
writes nothing.

### The Clip box

View > Clip...: a plane across the 3D view that cuts the picture, so the
inside of an assembly can be seen (item 1439). Axis is X, Y or Z; choosing one
puts the plane across the parts' middle on it. The slider runs from one end
of the parts to the other and moves the plane as it is dragged; Position
takes a value typed in mm. The side past the plane is not drawn, and Flip
shows the other side instead. The cut faces are capped in each part's colour.
Off, or closing the box, takes the plane away. The box stays up while the view
is turned. The model, its parts and every export are untouched, and the plane
is not saved with the document.

### The Bill of Materials box

Model > Bill of Materials...: the parts as lines, with how many of each,
volume, mass and size. Save CSV... writes the same table to a file; Close
shuts the box and changes nothing.

### The Mass Properties box

Model > Mass Properties...: the picked parts', or every part's, volume,
surface area, mass, centre of mass, bounding box and principal moments of
inertia, a block of words each, then the parts together where there are two
or more. Copy puts the words on the clipboard; Save as CSV... writes a row a
part and the totals last; Close shuts the box and changes nothing.

### The command search

Help > Search Commands..., or `Ctrl+K`: type part of a command's name, or
of another name it commonly goes by, and the list narrows to the commands
that can be used now. Enter or a double click runs the one picked; Esc
leaves without running anything.

### The error box

Shown when something went wrong that DX-CAD did not expect: one line saying
what happened, with the whole story in the log. Copy Details puts the
version, the platform and the error on the clipboard, Open Log Folder opens
where the log is kept, and Continue closes the box; the window carries on.

### The Flange dialog

Sheet Metal > Flange...: every choice of a flange on an edge of the picked
sheet part, the edge, the length, the angle, up or down, the bend radius,
the insets, the reliefs, the return, and the holes, cutouts and rounded slots
through its leg; the diagram's legend says the leg takes all three. Each value is checked as it is typed, with the reason beside its
field, the picture beside the fields shows what the field in focus means,
and the view shows the part faintly as it would be made. OK is enabled only
when the flange can be made. The Edge list holds the outline's edges and
then the edges of the flanges already there: the two ends of each one's leg
and its free edge, so a part with a flange on every edge of its base can
take more. On one of those Direction reads "towards the inside", the side
that flange's own bend has its inside, and "outward", and relief is
refused. F1 shows the command's steps, the one in hand marked. The corner
post of [the tutorial](tutorials/corner-post.md) is built with this dialog
alone. Return angle and Return turns bend a return its own way: any angle
above 0 and below 180, turned in, back over the base, or out, away from it;
they are read only when Return length is above 0. Hem makes the flange a
hem by name: closed, the leg folded flat onto the base, or teardrop, bent
past 180 round Teardrop radius until its free edge comes down to the base.
While one is chosen Angle and Bend radius are grey, since a hem has its own,
and Teardrop radius is read for a teardrop alone; an open hem is still
Angle 180 with Hem left at none.

All edges puts a flange on every free edge of the outline in one go. Ticked,
a table opens under the fields with a row for each of those edges: the edge,
then its Length, Length to, Angle, Direction, Bend radius, Return length,
Start inset, End inset and Corners. Every row starts with the fields' values
as they stood and is then its own; a number is typed in its cell and a choice
made in its list. A row whose edge is unticked gets no flange. The flanges
are made in the rows' order and are one undo step. A table's flanges take no
relief, holes or cutouts: those are given to one flange, with the box
unticked.

When a value is wrong the dialog says which edge, which value and why, as
"Edge 2: Angle 200: an angle is above 0 and at most 180." When each value is
right in itself but the flange would run into the part, it names the length
to shorten, the return first and then the leg, and the longest that works
there, which it finds by making the flange shorter.

Edit Flange changes a flange the model already has. Double-click the
flange's row in the Feature tree, or right-click it and choose Edit
Flange...: the dialog opens with the values the flange was written with, its
edge kept. OK writes the flange() call again and builds the part from that
flange on, everything made after it included, as one undo step. The view
shows nothing of the edit until then. A flange whose values the model works
out, from a variable or a loop, is changed in the model pane, which is put
on its line; an edit after which a later step no longer builds is refused
with that step's reason, and nothing changes.

### The Base Flange dialog

Sheet Metal > Base Flange...: the material and a stocked gauge of it, or
Custom with the thickness, the bend radius and the K-factor, for the sheet
part made from the closed sketch in hand. Each number is checked as it is
typed, and OK is enabled only when the part can be made.

### The Check Interference box

Model > Check Interference...: the pairs of parts that overlap, each with
the volume they share. The overlaps show in red in the view until the box
is closed. "Also list pairs closer than [ ] mm", empty to begin with: type a
gap and press Enter or List, and every pair that does not overlap and is
nearer than that is listed after the overlaps, with its gap to three places
and its two nearest points, and a red line is drawn between those points
until the box is closed. Touching faces read 0.000. Empty, the box lists
what it always did.

### The Check Collisions at Steps box

Model > Check Collisions at Steps... (item 1470): "Play [ ] seconds, looking
every [ ] seconds", offered first as one whole turn of the slowest part that
turns, in 72 steps (a timeline's length when nothing turns), and Check, which
looks again at what is typed (Enter in either field does the same). At each
step every pair of parts one of which moves is checked by the interference
check where the motion has them; touching, as a pin in its hole does, is not
an overlap. Each overlap is one line: the time, the step, the two parts and
the volume they share. Pick a line and the view shows the parts at that step,
what they share in red. Close puts every part back. Nothing is moved or fixed
by the check.

### The Check Manufacturing Process box

Tools > Check Manufacturing Process...: the findings of the check, a row
each, with the record it is about, the op and what is wrong, in words, as
`dxcad video check` prints them. There is no column for a fix: the box says
what is wrong and leaves the change to you. With nothing wrong it says so
and the table is empty.

### The Manufacturing Video box

The shortest way: open Tools > Manufacturing Video... on a saved model that has its
steps, then press Next, Next, Make Video, and Start in the box that says how long it
takes. With no steps yet, press Write starter steps first.

The box is one window in three parts, shown one at a time with Back and Next, each
with one plain sentence at the top saying what to do now. While it gets ready, a
small box opens at once and says what it is doing ("Reading 73 parts...", then
"Checking the steps for overlaps, 310 of 2,000...") with a bar and Cancel; the
window keeps answering, and Cancel stops it at once. Pairs whose boxes do not meet
are passed without the exact test, and a pair already checked with both parts
unchanged is not checked again. The box can be made wider and taller and opens at
the size it was left at; the Check column is shown next to Step, so it is always in
sight. A long part name is cut in the middle, its whole text in its tooltip; a name
with a comma in it stays one part. The title and the end text keep their line
breaks.

1. What happens: the steps, a table of Step (a typed number), What happens (Put in
   place, Slide into place, Lower into place or Test), Parts, Seconds, From and
   View, one row for each op() of the model. From is where a slide's or a lift's
   parts come in from, an axis (a lift starts from above, +Z; a slide along the
   longest side of its parts); a fit or a test is In place. View is This step's
   parts (where a step starts), Whole model, or a camera you saved (item 2035).
   Machine is Show the machine, as at first, or No machine for a making step's
    machine (the shop's, item 1609); the part says once that machines are scenery, not
    to scale with your machine (item 2041). Under the table, the Title, the Text (three lines), the
    Safety note and Show sizes of the step picked, your own words for the caption over
    the video's picture (items 2042 and 2059), and the line "Have someone qualified check the steps
   before anyone builds from them." Edit a cell, or Add Step and Remove; a step whose
   process takes values of its own has Details..., a form made from them (item 2046),
   written with the other edits. The order
   changes only by the typed number or in the script, as in the Assembly Sequence
   box; rows cannot be dragged. Next writes the op() lines into the model as one
   undo step. A finding of the process check is said in the Check column of its row,
   in words, and Next goes no further until it is put right; nothing is suggested.
   Steps the model writes inside another statement, such as a sequence(), are shown
   and edited in the script. When something is missing, this part says it in words
   with the button that puts it right: a model with no steps ("This model has no
   manufacturing steps yet, so the video would be blank.") offers Write starter
   steps, Make a quick build-up video instead (Animate with Build it up chosen) and
   Show me how (the guide); a model not trusted offers Trust; a project not saved
   offers Save. Write starter steps writes, on your press only, one op() per group,
   or per part outside a group, in the order your model registers them, as "fit" in
   3 seconds each, as text you edit: parts named by one pattern ("Saddle 1",
   "Saddle 2", or "Saddle 1 web", "Saddle 1 rib") share a step. It works out no
   better order: "In the order of your model. Change it to match your shop." The
   More line under the table opens video.yaml.
2. How it looks: Size, Quality (Quick preview, drawn at half size; Best quality,
   slower, path traced at full size; or Best quality, rendered in Blender, slower,
   the Blender found on this machine), "15 frames a second (quicker, for checking)",
   off at first, which draws every other frame and shows it twice for any quality,
   the video as long (item 2067), the title and the end text.
3. Make it: Save as, the file to write, whose "..." opens the save dialog for MP4
   and GIF videos in the folder of what is typed; the length; the time it takes,
   worked out when you press Make Video; and Make Video. Make Video is taken only for
   a file ending .mp4 or .gif (only .gif where this machine cannot write MP4);
   otherwise the line above the buttons says why. Cancel closes the box at any time.

The steps play only in the video made from the model as it stands and in that
video's own player: nothing here previews a change, and no control chooses between a
before, an after or a blended view.

### The step Details box

Details... under the Manufacturing Video box's table opens the values of the picked step's
process (item 2046): a form made from what the process takes, a line for words, a box for a
number with its unit and limits (at "(none)", one below its lowest, the value is left
out), a tick, a drop-down, and a table of rows with Add Row and Remove Row that shows 15
rows. OK keeps them for the step; they are written into the model as its op()'s
`details=` with the box's other edits at Next, one undo step. The same form shows the
assembly line's Stations... (item 2053). See [A process's details](manufacturing.md#a-processs-details).

### The Manufacturing Video consent box

After Save, before any frame is drawn for the video, a box says the video's
frames and length, the quality and the size. While it times a few of the
video's own frames, drawn the way the video draws them (item 2067: for each
kind of step, up to four kinds, its first frame with the step's start, one
early in it and one late, where a step's slowest frames are), and the writing
of the file, it shows a bar and Cancel. Then it says how long making the video
takes, "about" a time "between" a low and a high worked out step by step from
those frames, each step's frames scaled by how much it shows and the range
widened by how much the frames timed differ, that this is an estimate timed
on this computer now, and "DX-CAD cannot be
used for anything else until the video is finished. If you cancel, the parts
already drawn are kept, and starting the video again carries on from there."
Start makes the video; Cancel ends there and writes nothing. Frames kept
from the last video are not counted in the time.

The timing (item 2080) takes each kind's first frame before the rest, so a
making step with its machine, the whole model and a still are always among
the frames timed where the video has them, and it stops after 30 seconds
for Quick preview and Best quality; for Blender it times one frame of each
kind. The window keeps answering between frames, and Cancel stops it. The
range said is at most one and a half times from its low to its high. Every
frame timed is kept with the video's frames, so the video does not draw it
again, and a Cancel keeps those drawn: the time and the frames to draw are
what is left. A video short enough to be made in under two minutes is not
timed first: the box says its rough time at once. Once the video starts,
its progress box's time left goes on from the time said until a few frames
are drawn.

The video is made as parts, each about a twentieth of its frames (at least
30 frames, at most 40 parts), kept whole as each is drawn in a folder named
for the video beside it: scissor_lift.mp4 has scissor_lift.parts. The box
says how much disk the parts take until the video is joined. When that
folder is there from a video cancelled, stopped or interrupted, the box says
"14 of 20 parts are already drawn (70 percent); Resume carries on from
there", with Resume, Start again and Cancel, and the time counts only the
frames still to draw. Resume is offered only while the video.yaml, the
model, the quality, the size, the frame rate, the renderer and the theme are
those the parts were drawn for; otherwise the box says which changed and that
the parts cannot be used, with Start again and Cancel. Start again empties
the folder, after asking. Once the video is written the folder is removed,
unless "Keep the parts" is ticked.

### The Manufacturing Video getting-ready box

Tools > Manufacturing Video... opens this small box at once while the Manufacturing
Video box gets ready. It says what it is doing, "Reading 73 parts..." and then
"Checking the steps for overlaps, 310 of 2,000...", with a bar and Cancel. The window
keeps answering. Cancel stops it at once and opens nothing; when it is done, the
Manufacturing Video box opens.

### The Manufacturing Video review box

When the first video is made, the review box plays it in the window (Play, and
Open video for your own player; where this computer cannot play it there, it
says so). It asks "Your video is ready. Watch it through: are the steps, words
and order right?" with two answers. Change the steps opens the Manufacturing
Video box again. Looks right keeps the review beside the video. Where Blender
is ready, it then offers a Blender version (Keep this video, the default, or
Make Blender version); otherwise it says where the video is saved, with Open
video and Done. The window stays free while the box is up.

### The Manufacturing Video progress box

While the video is made, the rest of the window is greyed and takes no
clicks. The box says the stage ("Drawing frames", "Joining the parts", then
"Writing" and the file's name), a bar, "Frame 1,240 of 3,600 drawn, 2,360
left", the percent, the time gone and "about 2 h 10 min left", worked out
from the frames drawn so far once three are ("working it out" before), the
file's name, "You can lock the screen. Keep the laptop open and plugged in." and
Cancel. Item 2067: the computer is kept from sleeping while the video is made
(the screen may still lock), and let go at the end, on Cancel and on an error.
Cancel ends the work, keeps every finished part and
no half file, and the status bar says so: "Kept 14 of 20 parts (70 percent)
in scissor_lift.parts. Start the video again to carry on from there." A full
disk stops it with the same words. Closing DX-CAD while it works asks first;
yes cancels the video and then closes. `dxcad video update` says the same
estimate and the frames drawn on its error output, a line every 10 seconds
at most, its path written alone on its output as before.

### The Manufacturing Video panel

Tools > Manufacturing Video Panel: a dock along the bottom for the saved project in front. The line at its top names the video.yaml beside the project. The timeline bar below lays the video's segments across, each as wide as its frames and named by its kind and record (Title, Op 1.1, Close-up on B1, Lift at L1); after each run, the frames the model's change made stale since the last video are marked on it in red, and the tooltip over a mark says which frames and why ("op 1.1 longer by 0.5 s", "fastener B1 changed"). The list under it names each segment with its frames and what is stale in it. Under it, Add a shot puts a segment of your own into video.yaml after the segment picked in the list (before a closing outro where none is picked): pick a fastener for a close-up, a lifting point for a lift shot or an op for its segment from Record (Records on the selected part narrows it to those on the part picked in the 3D view, All records lists them again); the camera is an offset you type in mm from the record, a named camera you pick, or the 3D view as you placed it, taken as its offset; then the seconds, the parts to ghost (a drop-down of ticks) and their opacity. Add Shot writes it, keeping your other segments and their comments. Nothing chooses a camera or what to ghost for you. Size and Save as are the video's size and its file, whose "..." opens the save dialog for MP4 and GIF videos in the folder of what is typed. Check lists the checks' findings in the Findings table at the panel's foot, a row each with its record, its op and what is wrong; click a row and the 3D view zooms to its record, a fastener's, lifting point's or connection's point, or the part or the op's parts, its angles kept (a record with no place in the model is said on the status bar). Update preview and Update final make the video at Save as, quick at half size or path traced at full size; Publish keeps the next version in videos/ beside the project. Before any of them draws a frame, the line under the buttons says the checks' result, how many frames are to be drawn and about how long it takes; a finding stops it, listed in the Findings table. There is no before and after view of a changed shot: play the new one.

### The Licences box

Help > Licences...: the third-party notices as this copy of DX-CAD ships
them, every library it runs on with its version and licence, and the LGPL
texts in full.

### The Licence box

Help > Licence...: where this install's licence stands. Type a licence key
and press Activate, or sign in with the email address the licence was
bought with: Send code, then the six digits from the email and Sign in.
Deactivate gives the seat back for another computer. The box shows the
install id a seat is counted by.

Refresh, beside Deactivate, asks the licence service now for this licence's
latest state: after a licence is extended or given an add-on on the server,
press it and the box shows the new end date and products, with no restart.
While it waits the buttons are greyed and the box says "Checking...". If it
could not ask, the box says why in words: the service could not be reached,
"Too many checks, try again in a minute.", or the service's own refusal (a
seat released elsewhere says so, and the licence is no longer used on this
computer). Refresh is greyed, its tip saying why, while DX-CAD is set to work
offline or no licence is activated on this computer (a trial).
`dxcad licence refresh` does the same from the command line.

Licences go on sale on 1 November 2026, or the day the release's latest.json
names. Until that day, Activate, Send code and Sign in contact nothing: each
says, in a box titled "Licences from 1 November 2026", that licences (a paid
subscription) are available from that day, and that DX-CAD and its add-ons
cost nothing until your trial ends. Until then the box and the trial's
notices say "Licences are available from 1 November 2026." where they would
give a link to buy one. The box says each date once: one line for DX-CAD's
trial (the days left, its last day and the day editing and saving lock
without a licence) and one for the add-ons, "Free during your 30-day trial
(ends DATE)", which lock with editing unless a licence names them; it grows
to show every line in full, also after an answer. Deactivate is greyed
unless a licence is activated on this computer. When the licence service
cannot be reached, it says only "DX-CAD could not reach the licence service.
Check your internet connection and try again."; what went wrong is written
to DX-CAD's log, with no key, code, email or token in it. latest.json may
also name a day no trial ends before (its `trial_until`): a trial that would
end sooner then locks at 23:59 UK time on that day, and the box and the
notices say that day.

An activated licence is checked online at least every 14 days: once at every
start, whether or not it is due, and every 8 hours while DX-CAD is open when
it is due, the status bar saying "Checking the licence..." at a start that
needs it until the answer comes. DX-CAD never waits on the check, and if it
fails the licence as last checked is kept. If it could
not be (the computer offline that long, or the clock set back past the last
check), the box, the status bar and the command line say "Your licence could
not be checked online in the last 14 days", not that a trial has ended; the
next start with the network back checks it again with nothing typed, and the
key box holds the key last used, ready to activate again.

The box is titled "Licence Info". With a licence held, its top says it in
plain lines: "Licensed until 1 December 2027" (the licence's last working
day, or "Licensed, no end date"), "No. of Products: 4" (the add-ons the
licence carries, DX-CAD itself not counted), "No. of seats: 1", "Works
offline until 9 December 2026, then needs Internet to revalidate", "Products:
DX-CAD, Drafting Pro, Fabrication, Architecture, DX-EMS Link" (DX-CAD first,
then the add-ons) and "Install id:" with the install's id. A product DX-CAD
has no name for is shown as the licence writes it. Once a key is activated the key
box is cleared and shows only the key's hint, "Key ending" and its last group,
never the whole key.

With the trial over and no licence held, every start shows a box that does
not wait: the trial has ended, opening, viewing and exporting are still free,
editing and saving need a licence, with a "Buy a licence" link to the site,
"Enter a key..." to open Help > Licence, and a tick "Don't remind me again"
that keeps the box away at later starts. Help > Licence says the same either
way. Connect Claude Desktop on the start page is greyed then, its tip "Needs
a licence: your trial has ended. Enter a key in Help > Licence.", and a DX-CAD
server Claude Desktop starts still starts, answering every tool call with the
same words, so Claude Desktop shows the reason; both work again as soon as a
licence is held.

DX-CAD keeps the latest date and time it has seen on this computer, a moment
and nothing else, and never moves it back. If the computer's clock is set
more than a day before it and no licence is active, the box and the status
bar say "The computer's clock is set earlier than the last time DX-CAD ran",
with that day, and editing and saving wait until the clock is set right;
opening, viewing and exporting still work. This keeps a clock set back from
reopening a trial that has ended. It never locks before that day has
really passed, so never during the trial, which lets everyone edit
whatever the clock says, and never with a licence active, whose
add-ons stay granted too; a clock that jumps more
than two days ahead is not believed until a server's date agrees, so a
clock set ahead by mistake and set right again locks nothing; and a server's
date wins over the computer's. When DX-CAD has asked the network anyway
(the update check, the licence service), it compares the computer's clock
with the server's: more than an hour apart, the box says so ("Your
computer's clock is 3 hours behind the server's"), and a server more than a
day ahead counts as the latest time seen. Nothing locks on the gap alone.

### An add-on's panel

A greyed command of an add-on that is not installed opens a short panel:
the command, the add-on it belongs to and what the add-on adds, with a Buy
button that opens the add-on's page in your browser. Nothing is run and
nothing is sent.

### The Add Part Sheets box

Drawing > Add Part Sheets...: the model's sub-assemblies and parts, each
with a tick box, none ticked. Tick the ones that are to have a sheet of
their own and press Make Sheets; Cancel adds nothing. The sheets are
made five at a time, with a question after each five.

The search field above the list narrows it as you type: any part of the
name, upper or lower case alike. A part the search hides keeps its tick,
and gets its sheet. Tick all shown and Untick all shown tick or untick
the parts listed and no other; "N ticked" beside Make Sheets counts every
tick, shown or not. Enter in the search field does not make the sheets.

"Show the flat pattern on sheet metal parts' sheets", ticked at first,
gives the sheet of each sheet metal part a fifth view, its flat pattern;
with it off the sheets are made with their four views alone.

### The Watch and Export box

Project > Watch and Export... (item 1268): five ticks for the formats, STEP,
STL, DXF of flats and drawings, PDF of drawings and PNG pictures, and a
drop-down of ticks for the files to watch: the project itself and the
scripts and tables beside it (.py, .csv, .tsv, .txt, .json, .xlsx), all
ticked at first. Watch is on once a format and a file are ticked. While
watching, the box opens with the ticks in use and Stop Watching beside Watch.

### The Build Family box

Project > Build Family... (item 1270): the part's script and the table, each a box
with its "..." button, Python scripts and CSV tables, starting in the project's
folder, and five ticks for the formats, STEP, STL, DXF of flats and drawings, PDF
of drawings and PNG pictures. Build is on once both paths are given and a format
is ticked; the box opens with what it was last given.

### The Wall from Photo box

File > Wall from Photo... (item 1275): the photo, a box with its "..." button
for JPEG and PNG pictures; the lens's k1, k2 and focal length in pixels, left blank
to use the photo's own values or none; the rectangle's width and height and a check
length in mm; and two views, the photo and the squared photo, each panned with a right
or middle drag and zoomed with the wheel. A click on the photo marks a corner, red, up
to four, then two check points, blue; Clear Points starts again. Square Up is on once
four corners are clicked; Keep with Project once the photo is squared.

### The Insert Scan box

File > Insert Scan... (item 1393): the scan's file, a box with its "..." button for
PLY, PTS and XYZ files; the units its numbers are in (metres, millimetres, feet or
inches); where it goes, an offset X, Y and Z in mm and a turn in degrees about the
vertical axis, counter-clockwise seen from above; the site's survey point, its
easting, northing and elevation in the scan's own units, taken off every point first;
and the most points the 3D view shows. OK with no file says to choose one.

### The scan clip box and slice box

File > Scan Clip Box..., Scan Horizontal Slice... and Scan Vertical Slice... (item 1394):
the scan, picked from those the project links to; then the clip box's least and
greatest X, Y and Z in mm with Clip to the box ticked, or a horizontal slice's height
and thickness, or a vertical slice's first and second ends, X and Y in mm, and its
thickness. Draw Scan Vertical Slice opens it with the two ends clicked.

### The recovery box

Shown at the start when DX-CAD did not close cleanly: the tabs that had
changes not saved, each by its name and when it was kept. Recover opens
every one as a tab with its changes, Discard throws them away, and Later
leaves them for the next start.

### The Settings dialog

File > Settings...: the settings in groups. Mode is 2D drafting or 3D
modelling; View holds Show Planes; Runs, the seconds a run of the model is
given, and whether Claude may run models from Claude Desktop (trusted
projects only), the question Connect Claude Desktop asks once; Recovery, the minutes between keeps of
the unsaved tabs; Parts, the default material; Drawings, the number of parts
above which a new drawing asks to be laid out for speed and the dimension
style a new drawing starts with; Updates, whether to check at
the start; Controls, DX-CAD's own mouse and keys or the classic CAD
controls; and Assistant, its provider, model and address. OK keeps the
changes and Cancel leaves everything as it was. View's Toolbars... button
opens the Toolbars box, whose OK shows and hides the toolbars at once.

### The Keyboard Shortcuts box

Help > Keyboard Shortcuts: every action that has a shortcut, by menu,
action and keys, read from the window's own actions. The box at the top
searches actions and keys. Double-click a row and press the keys you want:
they are that action's shortcut at once, and the line under the table says
so. Keys another action already has are refused, the line naming that action;
change that one first. Reset Row gives the picked row's action its built-in
keys again, Reset All every action. Your own shortcuts are kept in your
settings, each as the action's name and its keys, and used each time DX-CAD
starts (item 1576).

Save as PDF... writes the rows the table shows as a card to print: one A4
page (more only when they do not fit at 7 pt), titled "DX-CAD keyboard
shortcuts" with the version, each menu a heading over its actions and their
keys as you have set them. With text in the search box, the card holds only
the rows shown. The save dialog opens in your Documents folder holding
"DX-CAD shortcuts.pdf", and the status bar says how many shortcuts and
pages were written (item 1581).

### The Suggest Mates box

Model > Suggest Mates...: the mates the picked part's features allow
against the parts near it, best first. Picking a row shows where the part
would go. Tick the ones to add and press Accept Checked, or Accept All;
Cancel adds none.

### The Import wizard

File > Import..., or Sketch > Import DXF...: a STEP file or a DXF drawing brought in in four
steps, Back and Cancel on each. 1. The file: typed, or found with Browse...; its format
is read from what it holds, not its name, so a DXF named .step is read as DXF. A DWG is
refused, and Next stays off: DX-CAD does not read DWG yet, so save it as DXF from the
program that made it. 2. Check, adding nothing: for STEP the units the file declares,
its solids, shells and faces, the names and colours it carries, how many solids are
valid, its open shells and its size, with a warning when it is under 1 mm or over
100 m across, which looks like a units mistake; for DXF its units, its layers with
the lines, arcs and circles on each, the closed loops, what will be left out and its
extents. 3. Place: STEP as one part or a part per solid, named from the file, its
scale and the units to read it in where the file says the wrong ones; DXF on which
plane, its scale and which layers, a drop-down of ticks with Select all and Clear,
every layer ticked to start, closed saying the layers ticked or "5 of 12 layers".
4. Summary of what Finish adds. Finish writes it
into the model (`import_step`, or the DXF's sketch as its own lines) and runs it, one
step for Undo; Cancel adds nothing. After a DXF the window works in 2D drafting, and
a STEP brought in while in 2D drafting turns it to 3D modelling; the status bar says
so. Nothing is previewed: the parts appear after Finish.

### The Edit Mate box

Model > Edit Mate..., or a mate's row in the Feature tree right-clicked or
double-clicked: the two parts and the face, hole or plane each names, shown
and not changed here; the kind; and the value, in mm for a distance and
degrees for an angle, greyed for coincident and concentric. OK writes the new
mate on the same line of the model and runs it, one step for Undo; Cancel
changes nothing. There is no preview: the parts move after OK. To mate other
faces, use Delete Mate, then Mate... or Suggest Mates....

### The Rotate box

Edit > Rotate..., with one part or more picked: the parts turned, named; the
axis, X, Y or Z of the model, the picked straight edge, the picked cylinder's
axis, or the picked planar face's normal, so a part turns in that face's plane;
where the axis passes, the picked parts' common centre (the default), the
origin, or a point typed in mm (a picked edge or cylinder passes through its
own line); and the angle in degrees, typed, negative the other way round, or
set by +90, -90 or 180. While it is up the view shows the axis as a thin line
and one preview, of the parts where OK would put them. A value that is not a
number, or an angle of 0, is named under the fields and OK waits. OK turns
them, one step for Undo; Cancel leaves everything as it was.

### The Move by Distances box

Edit > Move by Distances..., or the part's right-click menu, with one part
picked: the part, named, and its X, Y and Z distances in mm, each 0 to begin
with, negative the other way along the model's axis. A value that is not a
number is named under the fields and OK waits. OK moves the part once, one
step for Undo, its line in the model wrapped in `translate`; a move of 0, 0, 0
moves nothing and the status bar says so. Cancel leaves it where it was.

### The Box box

Model > Box... (item 1281): the new part's name, the first of box, box_2 ...
that no part has, then its width (X), depth (Y) and height (Z) in mm, each
more than 0. A name another part has, or a size that is not one, is named
under the fields and OK waits. OK writes the part's line and runs the model,
one step for Undo; Cancel changes nothing.

### The Hole box

Model > Hole..., with one flat face picked (item 1281): the part and the way
the face faces, shown; the hole's centre in mm in the model, where the face
was clicked or else its middle, dropped onto the face; the diameter; and the
depth, or Through, which greys the depth. A value that is not a number, or a
diameter or depth of 0, is named under the fields and OK waits. OK writes the
drill into the part's line and runs the model, one step for Undo; a centre
whose hole would not lie wholly on the face is refused by the run and the
model stays as it was.

The Standard drop-down (item 1346) is Diameter typed, as above, or ISO
metric: then a Kind, a clearance hole (fine, normal or coarse, ISO 273's three
series) or Tapped, and a Size, M3 to M24. Every number then comes from a fixed
table, shown under From the table: the diameter greys and shows the clearance
hole's or the tap drill's, and for a tapped hole the depth becomes Thread
depth, the table's to start with, the drill going the table's room past it
(M8: tap drill 6.8 mm, 1.25 mm pitch, thread 12 mm deep, drilled 17 mm deep);
Through threads the whole way. OK writes `clearance_hole` or `tapped_hole`
into the part's line. A tapped hole's bore is remembered as threaded, and a
drawing of the part shows its cosmetic thread: three quarters of a thin circle
at the thread's size where the hole is seen end on, and thin dashed lines as
deep as the thread where it is seen side on, in a view that shows its hidden
lines.

### The Fillet box

Model > Fillet..., with a part or edges of one part picked (item 1281): the
part, shown; the radius in mm; and the edges, every edge of the part, or the
edges picked (offered, and chosen first, when edges are picked). OK tries the
fillet once; a fillet the part cannot take is said in words and nothing is
written. Otherwise the fillet is written into the part's line and the model
run, one step for Undo.

### The Shell box

Model > Shell..., with faces of one part picked (item 1344): the part and the
faces left open, shown; the wall thickness in mm, more than 0. OK tries the
shell once; a wall the part cannot take is said in words and nothing is
written. Otherwise `hollow` is written into the part's line and the model run,
one step for Undo.

### The Draft box

Model > Draft..., with faces of one part picked (item 1344): the part and the
faces tilted, shown; the angle in degrees, not 0 and at most 89 either way,
more than 0 narrowing the part away from the neutral plane; and the neutral
plane, XY, XZ, YZ or a datum plane of the model. OK tries the draft once; one
the part cannot take is said in words and nothing is written. Otherwise
`draft` is written into the part's line and the model run, one step for Undo.

### The Loft box

Model > Loft..., with two or more flat faces picked (item 1344): the new part's
name, the first of loft, loft_2 ... that no part has, and the profiles listed in
the order they were picked, each by its part and the way its face faces. Smooth
(item 1466) runs one smooth surface through every profile instead of straight
between each two, written `smooth=True`. With Smooth ticked, three more fields
take part: Guide, the edges picked with the faces (straight lines and arcs in
one plane, from the first profile to the last), which the loft's outline
follows, written `guide=` as the `Sketch(...)` calls that draw them; and the
start and end tangents, each a direction typed as x, y, z (empty for none), the
way the loft leaves its first profile and arrives at its last, written
`start_tangent=` and `end_tangent=`. A smooth loft the kernel cannot build is
said in words and nothing is written. OK writes the new part's line and runs
the model, one step for Undo; Cancel changes nothing.

### The Sweep box

Model > Sweep..., with one flat face and the edges of a path picked (item
1344): the new part's name, the first of sweep, sweep_2 ... that no part has;
the profile, by its part and the way its face faces; how many edges the path
has; and the twist in degrees (item 1466), the profile turned that far about
the path from its start to its end, evenly along it, written `twist=` (0 for
none). OK writes the new part's line and runs the model, one step for Undo;
Cancel changes nothing.
### The Thread box

Model > Thread..., with one round face of a part picked (item 1457): the part and
the face (how far across and how long it is), shown; the size, M3 to M24,
starting at the one nearest the face; the length in mm, empty for the whole
face; and the hand, right or left. Under them the table's values for the size:
its pitch, major diameter and the minor diameters outside and in a bore
(ISO 724). The thread starts at the face's end further from the middle of the
part, a rod's free end or a hole's mouth. OK tries the thread once; one the part
cannot take is said in words and nothing is written. Otherwise it is written
into the part's line and the model run, one step for Undo.

### The Standard Part box

Model > Standard Part... (item 1463): the kind (ISO 4017 hex bolt, ISO 4032 hex nut
or ISO 7089 washer); the size, M3 to M24; a bolt's length, one of those ISO 4017
lists for the size (greyed for a nut or a washer); the thread, Cosmetic or Modelled
(greyed for a washer); the material, from the part materials (steel first); and the
name, which follows the standard and size, made free, until you type over it.

### The Sketch Point box

Sketch > Point..., with a sketch open (item 1464): the point's X and Y in mm, in the
sketch plane's own coordinates. OK puts it down as a figure of its own, one step for
the sketch's undo.

### The Sketch Text box

Sketch > Sketch Text..., with a sketch open (item 1464): the text, one line; the X and
Y in mm where its baseline starts; its height at the capitals, 5 mm offered; and its
turn in degrees, anticlockwise about that start. OK is greyed until there is some text
and a height above 0; a font this machine cannot draw the text in is said in words.

### The Assembly Sequence box

Model > Assembly Sequence... (item 1477): the steps of the model's
`sequence([...])`, one row each in the order written: the Step number, in a
field of its own, 1 to 999; the parts; the direction they come in from; the
distance in mm; and the seconds. The steps are played by their numbers, steps
of the same number in the order written. Type the numbers to change the order;
the rows cannot be dragged, sorted or moved. OK writes the numbers into the
model and runs it; a sequence made by code rather than written out as a list of
`step(...)` is refused in words. A model without a sequence shows how to write
one, and OK changes nothing.

### The Explode Step box

Model > Explode Step..., with parts picked (item 1467): the parts, shown; the direction
they are drawn moved in, +X, -X, +Y, -Y, +Z or -Z; and the distance in mm, more than 0.
OK writes the step into the model and runs it.

### The Insert Part box

Model > Insert Part... (item 1641): the part or assembly file, typed or chosen with
its "..." button, which opens in the project's folder and offers only .dxcprt and
.dxcasm files; the name the part has in this model, the file's name until one is
typed; and where it goes, X, Y and Z in mm and the turns about X, Y and Z in degrees.
A file that is not there, an empty name or a value that is not a number is said under
the fields as it is typed; OK with one of them inserts nothing and says why. OK writes the `place(...)` line and runs the model.

### The Array box

Drawing > Array..., once what is drawn by hand is picked and Enter pressed (item 1472):
the kind, Rectangular or Polar. A rectangular array asks its rows and columns, each a
whole number from 1 (two places at least in all), and the spacing between rows up the
sheet and between columns across it, in mm, below 0 the other way; OK makes the copies.
A polar array asks its places, the original among them, from 2, and the angle between
copies in degrees, anticlockwise, below 0 clockwise; after OK a click on the sheet is its
centre. Each copy is turned with its place. OK is greyed, and the line under the fields
says why, while a value makes no array.

### The Chamfer box

Drawing > Chamfer... (item 1473): Two distances, the chamfer's distance back from the
corner along the first line clicked and along the second, in mm, more than 0; or A
distance and an angle, its distance along the first line and the chamfer's angle to it
in degrees, more than 0 and less than 180. OK greys while a value makes no chamfer;
then the two lines are clicked, each on the side to keep.

### The Text Style box

Drawing > Text Style... (item 1475): the style's name, one of the drawing's to change or a
new one (up to 31 letters, digits, _ and -); its font, from those the core ships; its
height in mm, 0 for the drawing's text height; its width factor, 0.1 to 10; its oblique
angle, -85 to 85 degrees; and whether new text is lettered in it.

### The Multiline Text box

Drawing > Multiline Text..., after the click where its first line starts (item 1475):
its lines; buttons inserting the diameter, plus/minus, degree, square and centreline
symbols where the cursor is; a stacked fraction's top and bottom with Insert Fraction;
and the style it is lettered in. OK is greyed while there is no text.

### The Split Part box

Model > Split Part..., with one part picked (item 1462): the part, shown; the plane,
XY, XZ or YZ; how far it is moved along its normal, in mm (Z for XY, -Y for XZ, X for
YZ); and the second part's name, a free one offered. OK tries the split once: a plane
that misses the part, or cuts it into more than two pieces, is said in words and
nothing is written.

### The Move/Copy Body box

Model > Move/Copy Body..., with one part picked (item 1462): the part, shown; the
distances along X, Y and Z in mm; the turn in degrees and the axis it is about, X, Y
or Z through the middle of the part's bounding box, turned before the move; and Move
a copy, with the copy's name. OK is greyed until something moves or turns.

### The Save Wall DXF box

Sketch > Save Wall DXF... (item 1276): on the left every straight line traced, each
with its figure, its layer, its length and its ends; on the right the dimensions
placed, numbered in the order you placed them. Pick a traced line and Add
Dimension to place one after the others; pick a placed one and Remove to take it
out, the rest keeping their order. Nothing is placed for you. Save writes the DXF;
Cancel writes nothing.

### The Title Block dialog

File > Title Block...: the fields filled in once for every drawing,
company, drawn by, checked by, material, finish, general tolerance, drawing
number and revision, and the font and height the drawing is lettered in. OK
keeps them for every drawing made after; Cancel leaves them as they were.

Every text a title block shows has a line (item 974), the ones the sheet
fills itself too: title, model, scale, size, sheet and date, and the default
sheets' customer, project, drawing type and status, manufacturing order
number, copyright statement, sheet count and revision table. A text the
sheet fills itself shows what it fills it with, greyed, as its hint: left
blank it stays automatic, typed it is used instead. File > Title Block...
lists every sheet's texts, as defaults for each new drawing; the Title
Block... button in Drawing properties lists the texts of the drawing in
front's own sheet, kept in its .dxcdrg, and OK there is one undo step. The
lines scroll; the font, the text height, OK and Cancel stay in view.

A value in the title block can be changed where it stands: double-click it
on the sheet and a box opens over it, holding what it shows. Enter keeps
what is typed, one undo step; Escape, or a click elsewhere, leaves it. A
value the sheet fills itself says so in the box, "Automatic: ...", and may
be typed over; clearing the box gives the automatic value back. The title
block's right-click menu has Edit Title Block... for every field at once,
beside Reset Text Positions.

### The Toolbars box

View > Toolbars..., or the Toolbars... button in File > Settings: every
toolbar the window has, the add-ons' too, in the order they stand, ticked
if it is shown. Show All ticks every one and Hide All unticks them; OK shows
and hides them together and keeps the choice for the next start, and Cancel
leaves them as they were.

### The Version History box

File > Version History...: the model's versions, newest first, each with
its time, who made it and what changed. Choosing one shows, as text, the
lines taken out (-) and put in (+) from it to the script in the pane; there
is no 3D preview. Restore puts it in the pane and builds it, as one undo
step, and keeps it as a new version; Save as .py... writes its text to a
file; Close changes nothing. An agent lists them with list_versions and
restores one with restore_version.

### The Save a Copy for Older DX-CAD box

File > Save a Copy for Older DX-CAD..., on a part's or an assembly's tab: it
says that DX-CAD 0.1.10 and earlier cannot open files saved by 0.1.11, and
asks where to write a copy they open (schema 3). Copy to: offers
NAME-for-older-dxcad beside the file, or Untitled-for-older-dxcad in your
Documents folder when the file is not saved yet; its "..." opens the save
dialog for the file's kind in the folder of what is typed. OK, greyed while
the box is empty, writes the copy; the file you are working on is not
changed. Cancel writes nothing.

### The Add Table box

Drawing > Add Table..., with a drawing tab in front. The grid holds the table's
cells, its first row the columns' titles, as a CSV file's first row is; Columns:
and Rows: set its size (the grid shows 15 rows at a time). CSV file: takes a
path, typed or picked with its "..." button, and Read fills the grid from it.
Title: is drawn over the table, centred; "Draw the columns' titles as a header"
and "Wrap long cells onto further lines" are ticked to begin with, and Text
height: is in mm on the sheet. OK puts the table on the sheet as one undo step
(item 1535).

### The Parts List Layout box

Drawing > Parts List Layout..., with a drawing tab in front, for the sheet in
front's parts list. The table lists the list's columns, each with its width in
mm on the sheet; a blank width keeps the sheet's own. Text height: and Row
height: in mm, at "the sheet's own" for what the sheet would use. Wrap long
cells onto further lines runs a description longer than its column on to
lines under it in the same row, which grows, and the rows below move down; the
pages the list runs on to keep it. OK sets it as one undo step; a drawing that
uses any of it is saved in drawing format 3 (item 1527).

### The Sheet Setup box

File > Sheet Setup..., with a drawing tab in front, for the sheet in front.
Size: is any of the sheet sizes (its list shows 15 at a time). Orientation:
turns it Landscape or Portrait; a portrait sheet of DX-CAD's default title
block draws its upright layout, as A4 portrait does, scaled to the size.
Title block: is the size's own (what every sheet had before), DX-CAD's
default, ISO 7200 or ANSI drawn at the sheet's size, either of them with a
row more for the customer, the project, the status and who approved it
(item 1524), or A DXF file, whose
path goes in Template file: with a "..." that opens the file dialog for DXF
files in the folder of what is typed. A path is kept relative to the drawing,
so the drawing finds its template after the folder moves; a file that is not
there is refused and nothing changes. OK, greyed while A DXF file has no path,
sets all three as one undo step; Cancel changes nothing. Number the sheets
1 of N over the whole drawing numbers every sheet of the drawing in order,
the pages a parts list runs on to counted, in place of each sheet counting
its own pages; a sheet number typed in the Title Block box is kept over it.
Changing it is an undo step of its own (item 1524). A drawing that uses
an orientation or a template is saved in drawing format 3, which DX-CAD 0.1.10
and earlier refuse in words; a drawing that uses neither is saved as before.

### The What's New box

Shown once after an update: what changed in the version now installed, as
its release notes say it. Close shuts it.

## Keyboard shortcuts

Every action that has a shortcut, as Help > Keyboard Shortcuts lists it.
The table is written by `python -m dxcad.docsgen shortcuts` from the
window's own actions, and a test fails if it drifts. Ctrl is Cmd on a Mac.

<!-- generated by python -m dxcad.docsgen shortcuts -->

| Menu | Action | Keys |
| --- | --- | --- |
| File | New Part | `Ctrl+N` |
| File | Open... | `Ctrl+O` |
| File | Save | `Ctrl+S` |
| File | Save As... | `Ctrl+Shift+S` |
| File | Save Model | `Ctrl+Shift+M` |
| Edit | Undo | `Ctrl+Z` |
| Edit | Redo | `Ctrl+Y` |
| Edit | Delete | `Del` |
| Edit | Copy Picture | `Ctrl+Shift+C` |
| Edit | Go to Line... | `Ctrl+G` |
| Edit | Find... | `Ctrl+F` |
| Edit | Find Next | `F3` |
| Edit | Find Previous | `Shift+F3` |
| Edit | Replace... | `Ctrl+H` |
| View | Fit Selection | `Shift+F` |
| View | Zoom Window | `W` |
| View | Hide | `H` |
| View | Show All | `Shift+H` |
| View | Continuous Orbit | `Ctrl+Shift+O` |
| View | Assistant | `Ctrl+Shift+A` |
| Model | Run Script | `F5` |
| Sheet Metal | Show Flat Pattern | `Ctrl+Shift+F` |
| Drawing | Ortho | `F8` |
| Drawing | Polar | `F10` |
| Help | Help on This | `F1` |
| Help | Search Commands... | `Ctrl+K` |
| Window | Next Tab | `Ctrl+Tab` |
| Window | Previous Tab | `Ctrl+Shift+Tab` |

<!-- end of generated shortcuts -->

## The model pane

The pane on the right is the model.py, and it is the document's source of
truth: the shapes in the scene are what the last run of that text built.
Typing in it changes nothing until the model is run.

- **Run Script**, or **F5**, runs it. What it prints goes to the output pane,
  and a model that raises puts the cursor on the line that raised, with the
  helper file's own line above it when the failure was in a file beside the
  model.
- **Run on Change** watches the model.py on disk, and its helpers, and runs
  the model again whenever one of them is saved. It is for an editor in
  another window: the pane follows the file rather than the other way round.
  It is off for every new window and is taken off again by New and by Open.
- **No Time Limit** lifts the limit a run is given, a minute unless
  Settings > Runs sets another, from 5 s to an hour. A run happens on the
  window's own thread, so a model that never ends is a window that never
  answers again; the limit is there so that a typo costs a minute rather than
  everything typed since the last save. A run or a check the limit stops says
  so in one sentence, on the status line, in the output pane and in Copy
  Details alike ("Stopped at the 60 s time limit; Model > No Time Limit lifts
  it"), with no trace and no line of the model marked, and the document is as
  it was before the run. The tick is remembered from one session to the next,
  and stays through New, Open and a change of tab; an agent's run in the
  window is held to the same limit.
- **Check Model** runs the model and says what it would change without
  changing anything, and **Show in Script** goes the other way, from a part in
  the scene to the line that built it.
- **Adopt Parts** is for a document holding parts no model builds, which is
  what an older project looks like: it writes each of them to a file beside
  the project and adds the line that reads it back, so the model builds
  everything again.

## The model a project carries

A part or assembly file is something people are sent, and the model inside one is a program.
So a project opened from a file is asked about before its model is run for the
first time, by Run, by F5 or by Run on Change: the question says that a model
is Python and runs with your own permissions, and names the project. Answering
no runs nothing and changes nothing. Answering yes runs it, and the window
does not ask again until it is given another project.

A model you opened by name, one you typed into a new project and one the
window wrote itself are your own and are never asked about.

Whether any of this looks right on a desktop is a manual check: the suite
drives the window offscreen, where nothing is drawn. The scene itself, the
orbiting and the picking, is the one part of DX-CAD no test can see.

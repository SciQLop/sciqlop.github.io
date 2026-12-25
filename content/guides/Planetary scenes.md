---
title: Planetary scenes
description: Draw an orbit around Earth, Mars or Mercury, with the magnetopause and the bow shock.
---
> [!info] New in 0.15

Where was the spacecraft? A planetary scene answers at a glance. It draws the planet, its magnetopause and its bow
shock, seen from three sides, and you add the orbits you want.

![[planetary_scene.png|The Earth, its magnetopause and bow shock in three projections, with the orbit of MMS1 on 16 October 2015]]

# Without code

1. In the **Products** tab, open **Scenes** and drag **Earth environment** onto a panel. **Mars environment** and
   **Mercury environment** are there too.
2. Drag a spacecraft position onto the scene, for example one from the `speasy › cdpp3dview`
   folder, the orbits of the CDPP's 3DView service.
3. Move in time as usual. The orbit follows the panel's time range.

To try another model of a boundary, open **Models** in the Products tab and drag one onto the scene. To change the
coordinate frame, select the scene and pick it in the **Properties** tab: GSM follows the Earth's magnetic axis, GSE the
plane of the Earth's orbit.

# From Python

```python
from SciQLop.user_api import TimeRange
from SciQLop.user_api.plot import create_plot_panel

panel = create_plot_panel()
panel.time_range = TimeRange("2015-10-16", "2015-10-17")
scene = panel.plot_scene("Earth environment")
scene.add_trajectory("MMS1")
```

| Call | What it does |
|---|---|
| `scene.add_trajectory(source)` | Adds an orbit. `source` is a 3DView spacecraft name, a Speasy identifier or a product path. |
| `scene.set_boundary(kind, model)` | Changes a boundary: `scene.set_boundary("magnetopause", "shue1998_omni")`. |
| `scene.set_frame(frame)` | Redraws everything in another frame, such as `"GSE"` or `"SM"`. |

`scene_plot_of(plot)`, in `SciQLop.user_api.scenes`, gives you the same handle for a scene you dropped by hand.

# Which models

| Planet | Magnetopause | Bow shock |
|---|---|---|
| Earth | Shue 1998 | Jelínek 2012 |
| Mars | Vignes 2000 (magnetic pile-up boundary) | Vignes 2000 |
| Mercury | Winslow 2013 | Winslow 2013 |

By default, the Earth models use a typical solar wind: 2 nPa and no north-south field. Their **OMNI** versions
(`shue1998_omni`, `jelinek2012_omni`) use the solar wind measured at that time, and draw how far the boundary moved
during the panel's time range.

> [!warning] A model is not a measurement
> These boundaries are averages fitted on many crossings. The real one can be an Earth radius away, or more. The models
> also ignore the few degrees that the Earth's own motion adds to the solar wind direction.

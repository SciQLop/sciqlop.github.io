---
title: Catalogs of events
---
In this tutorial we are going to use SciQLop to create a catalog of events and use it to browse data.

> [!info] This page shows SciQLop 0.15
> Catalogs changed a lot in 0.15. **Still on 0.14?** Three things differ:
>
> - Your catalogs are under **My Catalogs**, and in Python their paths start with `"My Catalogs//"`.
> - Changes are not saved by themselves. Click the save icon next to **My Catalogs**.
> - Shared projects, public catalogues and smart catalogues are missing, and so is the right-click menu of an event.
>
> When you update, SciQLop imports your catalogs at the first start.

# Creating a catalog of events

"Events" are at the center of in situ measurement analysis. Their simplest form represents a couple of times `(begin, end)`. The concept of event in SciQLop, however, is far richer as it can also contain lots of metadata that are very useful. The best definition of a catalog could simply be "a collection of events".

After [[Basic Plotting Workflow|plotting data]], here centered on a nice crossing of the Earth magnetopause by MMS, we start by opening the **Catalogs** tab, on the left side bar next to **Products** and **Properties**.

## The catalog tab

The Catalogs tab has two parts. On the left, a tree of catalogs. On the right, the events of the catalog you select.

![[catalog_view_with_data.png]]

The tree has three sections:

- **My catalogues** holds your own. New ones go there.
- **Shared** holds the projects you build with other people. See [[#Sharing catalogs]].
- **Reference** holds lists you can read but not change: the public catalogues, those of AMDA, and those of your plugins.

> [!watch]- Watch: the three sections
> ![[catalog-tree-sections.svg|The Catalogs pane has three sections. My catalogues holds your own catalogues, and new ones go there. Shared holds the projects shared with other people, yours or theirs. Reference holds read-only lists, such as the public catalogues.]]

A colour swatch sits in front of each catalog name. It is the colour of that catalog's events on the plots. Double-click the swatch to pick another colour.

Let's create our first catalog. Under **My catalogues**, double-click the grey **New catalogue…** row, type a name and press Enter. Right-clicking **My catalogues** and choosing **New › Catalogue** does the same. Now select the new catalog. The table on the right lists its events: none for now. It has a **Start (UTC)** and a **Stop (UTC)** column, and every piece of metadata you add later gets its own column.

Next, show the catalog on the plot panel. Drag the catalog from the tree and drop it onto the panel. Two other ways:

- right-click the catalog in the tree and choose **Add to panel '…'**
- right-click the panel, open the **Catalogs** submenu and tick the catalog

> [!watch]- Watch: show a catalog on a panel
> ![[show-a-catalog.svg|Open the Catalogs pane with its icon on the left edge, then drag a catalog onto a panel. Its events are drawn as coloured spans on every plot.]]

## Creating an event

Each plot panel has its catalog controls at its bottom, next to the time controls:

- **Catalog mode**: `View`, `Jump` or `Edit`. **Ctrl+Shift+M** cycles through them.
- **Add to**: in `Edit` mode, the catalog that receives new events.
- **Zoom out**: in `Jump` mode, how much context to show around an event.

![[catalog_view_config.png]]

Set **Catalog mode** to `Edit` and check that **Add to** shows your new catalog. No catalog on the panel yet? The **New catalog…** button there makes one. Then:

1. Hold **Shift** and click on a plot. This starts the event.
2. Move the mouse to the other end of the event.
3. Click again to finish it. **Esc** cancels.

> [!watch]- Watch: create an event
> ![[create-an-event.svg|Set the panel's Catalog mode to Edit. Hold Shift and click on a plot to start the event, move, then click again. It is added to the catalog named in "Add to".]]

The event appears as a coloured zone spanning all plots of the panel, and as a new row in the event table.

The **Add event** button above the event table is another way. It drops an event at the center of the panel you are working in, one tenth of the visible range wide.

![[one_event.png]]

We want the event to define the first boundary layer encounter from the magnetosphere. To do that, click on the left (resp. right) border of the event, the light blue line should turn into a darker blue, indicating the border is now selected. Just select it and slide it to the right (resp. left). Notice the `start` and `stop` times in the event table dynamically change as you slide the borders.

You can also press the left mouse button in the colored zone representing the event and slide the whole zone left/right to adjust the location of the event. This only works in `Edit` mode. In `View` and `Jump` modes the events are locked.

> [!watch]- Watch: move, resize or delete an event
> ![[edit-an-event.svg|In Edit mode, drag an edge of an event to resize it or its middle to move it. Right-click it and choose Delete to remove it from its catalog.]]

Right-click an event for the rest: **Edit attributes…**, **Show in Catalogs**, **Zoom to event**, **Copy start and stop** and **Delete**. Editing and deleting need the `Edit` mode.

One great advantage of SciQLop is that zooming in and out is super efficient therefore precisely defining the start and stop times of the events is super easy. Here is the event selected precisely on a zoom around it.

![[one_event_zoomed.png]]

You can also type the times: double-click a `start` or `stop` cell in the event table.

> [!tip] Nothing to save
> Every change is stored as you make it.

Let's continue to add more events, the following screenshot shows two additional ones:

![[three_events.png]]

## Reviewing events

Now we have multiple events in our new catalog. Say we want to review them one by one, that is, inspecting some data for the time intervals of each of the events. In the case of the above dummy catalog, all three events are close to each other so what you would probably do is scrolling in time and zooming around each of them.

However, most of the times, your events will be far in time from one another, possibly months or even years apart. Scrolling in time would not be a smart option as it would trigger lots of useless downloads.

SciQLop allows users to "jump" from one event to another. To do that, change the **Catalog mode** to `Jump`. In this new mode, you will not be authorized to edit the event position and boundaries as we did above. However, selecting an event in the event table will automatically set the time range of the panel around the selected event.

> [!watch]- Watch: jump from event to event
> ![[jump-to-an-event.svg|Set the panel's Catalog mode to Jump. Each event picked in the Catalogs pane's list moves the panel to it; with Zoom out at 2, the event fills half the panel.]]

>[!tip] Zoom out
>The **Zoom out** box, shown in `Jump` mode, sets how much context you get around an event. The visible range is that many times the event duration, centered on the event. The default `×2` leaves half an event of margin on each side. `×1` fills the panel with the event.

![[jump_one_event.png]]

In above screenshot, we selected the first event on the list.

Now, selecting events one after the other, either by clicking on it, or with the arrow keys of your keyboard, will jump from one event to the next, letting you review tons of events in no time.

## Renaming and metadata

Let us now rename our catalog, and also set some metadata. Everything happens in the Catalogs tab:

- To rename a catalog, double-click its name, or right-click it and choose **Rename…**.
- To edit an event's metadata, edit its cell in the event table. Select several rows before editing a cell, and the new value goes to all of them.
- **Add attribute…**, above the table, adds a metadata column to the selected events, or to all events when none is selected.
- **Columns** shows, hides and reorders the table columns.
- The filter boxes above the tree and the table search catalogs and events. **Show only these on the plots** makes the panels follow the table's filter.
- Drag events from the table onto another catalog to add them there too. Hold **Shift** to move them instead, or **Ctrl** to make independent copies.

## Letting a search fill the catalog

> [!info] New in 0.15

A **smart catalogue** is a search that stays up to date: its events are those that match, now and later.

1. Right-click **My catalogues** and choose **New › Smart catalogue…**.
2. Type a search in the box above the events, for instance `tag:shock density:>10`: the events tagged *shock* whose `density` metadata is above 10. The box suggests names as you type, and underlines what it doesn't understand.
3. Press **Save**.

A funnel marks it in the tree. You can't edit its events there: edit them in the catalog they come from. To get a normal catalog with the events it holds today, right-click it and choose **Freeze…**.

## Using published event lists

> [!info] New in 0.15

Hundreds of public catalogues are ready to use: CMEs, flares, shocks, magnetopause crossings and more. They come from papers, mission teams and services such as DONKI and AMDA. You need a free account for them: see [[#Sharing catalogs]].

- **Browse them** in the Catalogs tab, under **Reference › Public catalogues**. Select one to load it, then drag it onto a panel.
- **Find those that cover what you are looking at**: right-click the panel, then **Catalogs › Public catalogues here…**. The list shows how many events each one has in the panel's time range.
- **Change one**: right-click it and choose **Copy into a project…**. The copy is yours.

## Sharing catalogs

> [!info] New in 0.15

To build a list of events with colleagues, put it in a shared **project**. Everybody sees the changes as they happen, and every change is kept in the history. The projects live on our catalogue server, **CoCat**, which is free and open to everyone.

1. Right-click **My catalogues** and choose **Sign in…**. Your browser opens: sign in, or create your account there.
2. Right-click **Shared** and choose **New › Project…**, then create catalogs in it.
3. Right-click the project and choose **Sharing…** to invite people by email. A viewer can only look; an editor can change things.

> [!watch]- Watch: share a project
> ![[share-a-catalog-project.svg|Signed in to CoCat, right-click a project under Shared in the Catalogs pane and choose Sharing…. Type the person's email, pick a role and click Invite: the invitation waits under Pending invitations.]]

When you sign in, SciQLop offers to move **My catalogues** into your account too. It then follows you to your other computers, and still only you can see it.

Good to know:

- **Talk about an event**: right-click it and choose **Discussion…**.
- **Go back in time**: right-click a catalog or a project and choose **History…**.
- **Work offline**: your changes are sent when the server is back.
- **Colleagues without SciQLop** can use their browser: [sciqlop.lpp.polytechnique.fr/cocat](https://sciqlop.lpp.polytechnique.fr/cocat/). The [CoCat documentation](https://cocat-rs.readthedocs.io) covers the web pages and the Python package.

# Catalog overlays: several catalogs on one panel

So far we have worked with a single catalog, but nothing stops you from showing several at once. Drag two or three catalogs onto the panel, and all of them get drawn: the events of each catalog appear as coloured zones in that catalog's own colour, so a magnetosheath interval from one catalog and a magnetopause crossing from another are told apart at a glance. The zones span all the plots of the panel, exactly like the event we created above. The event table still shows one catalog at a time: the one selected in the tree.

SciQLop picks each catalog's colour from a palette of nine colourblind-safe colours, so two catalogs can occasionally end up with the same one. To change it, double-click the catalog's swatch, or right-click the catalog and choose **Set color…**. **Reset color** goes back to the automatic one.

You can also colour the events *within* a catalog: right-click the catalog and open **Color by…**. `Uniform (default)` is one colour for the whole catalog. Choosing a metadata column instead colours each event by its value: one colour per distinct label for text columns (**Category colors…** lets you pick them), a colormap for numeric ones (**Configure colormap…** lets you pick the colormap and its min/max).

> [!watch]- Watch: colour events by a value
> ![[color-events-by-attribute.svg|Right-click a catalog in the Catalogs pane, open Color by… and pick an attribute such as rating. Each event on the plots takes the colour of its value.]]

You can also manage catalogs without leaving the plot. Right-click on the panel and open the **Catalogs** submenu. It lists every catalog with a checkbox. Each catalog already shown on the panel gets its own entry on top, with **Remove from panel**, the colour actions and **Color by…**. The **Mode** submenu there switches the catalog mode too.

## Building a catalog from data

Catalogs do not have to be drawn by hand. The `SciQLop.user_api.catalogs` module creates them from Python, for instance from a notebook opened in SciQLop. Let's build one from the MMS1 ion density: intervals where the density exceeds 10 cm⁻³ are a crude but effective magnetosheath detector.

```python
import numpy as np
import speasy as spz
from datetime import datetime
from SciQLop.user_api import TimeRange
from SciQLop.user_api.plot import create_plot_panel
from SciQLop.user_api.catalogs import catalogs

start, stop = datetime(2015, 10, 16, 10), datetime(2015, 10, 16, 16)
panel = create_plot_panel()
panel.time_range = TimeRange(start, stop)
panel.plot("speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS//mms1_dis_numberdensity_fast")

n = spz.get_data("cda/MMS1_FPI_FAST_L2_DIS-MOMS/mms1_dis_numberdensity_fast", start, stop)
inside = n.values[:, 0] > 10
edges = np.diff(inside.astype(np.int8), prepend=0, append=0)
starts, stops = np.flatnonzero(edges == 1), np.flatnonzero(edges == -1) - 1
events = [(n.time[a], n.time[b], {"region": "magnetosheath"}) for a, b in zip(starts, stops)]

catalogs.save("Catalogs (cocat-rs)//magnetosheath", events)
print(catalogs.list("Catalogs (cocat-rs)"))
```

Catalog paths are `//`-separated like product paths, and the first segment is the provider: `Catalogs (cocat-rs)` is the one behind **My catalogues** and **Shared**. Without a project name, as here, the catalog goes to **My catalogues**. For a shared project, write `"Catalogs (cocat-rs)//My project//magnetosheath"`. Each event is a `(start, stop)` or `(start, stop, metadata)` tuple, and any datetime-like value works for the bounds (here `numpy.datetime64` straight from speasy). `catalogs.save` creates the catalog if needed and replaces its events otherwise, so you can rerun the cell after tweaking the threshold; `catalogs.create` refuses to overwrite an existing catalog, `catalogs.add_events` appends to one, and `catalogs.get` returns it as a `speasy.Catalog`.

The new catalog shows up in the catalog tab immediately, and it is already saved. Drag it onto the panel to see its zones.

The notebook can also attach the overlay itself, with `PlotPanel.add_catalog_overlay`:

```python
overlay = panel.add_catalog_overlay("Catalogs (cocat-rs)//magnetosheath", override_color="#50FF8800")
overlay.remove()  # or panel.remove_catalog_overlay(overlay)
```

A colour name or `#RRGGBB` is opaque, and the zones then hide the data underneath. So give `override_color` some transparency: `#AARRGGBB`, with the transparency first, or `rgba(255, 136, 0, 0.3)`.

![[catalog_from_data.png]]

A catalog can also stay attached to a panel without drawing its zones: untick **Show spans** in its entry of the panel's **Catalogs** menu, or pass `show_spans=False` to `add_catalog_overlay`. `Jump` mode still works with it. Handy for a catalog you only navigate with, like a list of flybys.

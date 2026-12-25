---
title: Plot templates
---

You often look at the same products, in the same order, for another date. Don't rebuild the panel each time:

1. **Save it as a template**, and open it again in one click. No code.
2. **Script it** with the [[Python API]], when you want full control.

If you have never made a panel, start with the [[Basic Plotting Workflow]].

# Panel templates

Build a panel you like, by hand or from a script. Then right-click it and choose **Panel templates › Save as template…**. From Python, with `p` your panel:

```python
p.save_template("my_mms_overview")
```

A template stores the products of each plot, in order, with their adjustable inputs. It also keeps the axis scales and ranges, and the time range. Curve colours and styles are not kept. Only products from the product tree are saved: data you plotted from arrays or a function is skipped.

Saved templates appear in the **Templates** section of the **welcome page**. Click a card to open the template in a new panel. Right-click it to rename or delete it.

Templates are plain JSON files. To share one, right-click the panel and choose **Panel templates › Export template…**, which also writes YAML. Your colleague imports it with the **Import…** card of the welcome page. A panel opened from a template gets an **Update template** entry in the same menu, to save your changes back.

The file format, and how templates relate to Speasy proxy share links, is described in [[Template format]].

# Scripting a routine plot

This script makes the panel below: one day of MMS1, with the ion spectrum, density, velocity, magnetic field and temperatures.

![[simple_mms_template.png|Five plots of MMS1 data over one day: ion spectrum, density, velocity, magnetic field and the two temperatures]]

Open a notebook in SciQLop (**Tools › Open JupyterLab**) and import the plotting functions:

```python
from SciQLop.user_api.plot import *
```

Create a panel, set its time range, then add one plot per product:

```python
p = create_plot_panel()
p.time_range = TimeRange("2020-12-19", "2020-12-20")
p.plot("speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS//mms1_dis_energyspectr_omni_fast")
p.plot("speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS//mms1_dis_numberdensity_fast")
p.plot("speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS//mms1_dis_bulkv_gse_fast")
p.plot("speasy//cda//MMS//MMS1//FGM//MMS1_FGM_SRVY_L2//mms1_fgm_b_gse_srvy_l2")
p.plot("speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS//mms1_dis_tempperp_fast")
```

>[!tip] Get the product path easily
> Don't type these long names. Drag the product from the Products tab into the notebook cell.

The last plot, `p.plots[4]`, shows the perpendicular temperature. Draw the parallel one on top:

```python
p.plots[4].plot("speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS//mms1_dis_temppara_fast")
```

Give the density and the temperatures a log scale:

```python
p.plots[1].y_scale_type = ScaleType.Logarithmic
p.plots[4].y_scale_type = ScaleType.Logarithmic
```

You can save this panel as a template too:

```python
p.save_template("mms_moments_overview")
```

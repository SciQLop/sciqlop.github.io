---
title: Virtual products
---
You need a quantity that no archive serves: a plasma frequency, a field in another frame, an instability threshold. Write it as a short Python function, and SciQLop plots it like any other product. That is a **virtual product**.

This tutorial computes one from MMS data, the mirror mode threshold. You need a little Python, and the [[Basic Plotting Workflow]].

# How it works

Two steps:

- write a function that takes `start` and `stop`, and returns the data between them

```python
def mirror_mode_threshold(start, stop):
    my_prod = ...  # compute your product the way you want
    return my_prod
```

- tell SciQLop about it:

```python
create_virtual_product(
    "mms_vprods/mms1/mirror", mirror_mode_threshold,
    VirtualProductType.Scalar, labels=["Mirror mode threshold"])
```

The product appears in the Products tab, under `mms_vprods/mms1/mirror`. Drag it onto a panel. SciQLop calls your function with the panel's time range, again each time you move. The rest of this page fills in the function.


# Open a Jupyter notebook

Open JupyterLab from **Tools › Open JupyterLab**, then click **Python 3 (jupyqt)** under **Notebook**. This notebook runs inside SciQLop, so it can drive it.

![[jupyterlab.png]]

## Mirror mode instability threshold

A plasma whose ions are hotter across the magnetic field than along it can grow mirror waves. The quantity to watch is:

$$
C = \beta_\perp\left(\frac{T_\perp}{T_\parallel}-1\right)
$$
with $\beta_\perp = 2\mu_0P_\perp/B^2$

The plasma is unstable when $C$ is above 1. Import what creates a virtual product:

```python
from SciQLop.user_api.virtual_products import create_virtual_product, VirtualProductType
```

Then Speasy, to get the data, and SciPy, for the physical constants:

```python
from speasy import SpeasyVariable
from speasy.signal.resampling import interpolate
import speasy as spz
import scipy.constants as cst
```

The function:

```python
def mirror_mode_threshold(start_time: float, stop_time: float) -> SpeasyVariable | None:
    mms1 = spz.inventories.data_tree.cda.MMS.MMS1
    ions = mms1.DIS.MMS1_FPI_FAST_L2_DIS_MOMS
    products = [ions.mms1_dis_temppara_fast,
                ions.mms1_dis_tempperp_fast,
                mms1.FGM.MMS1_FGM_SRVY_L2.mms1_fgm_b_gse_srvy_l2,
                ions.mms1_dis_numberdensity_fast]

    tpara, tperp, b, n = spz.get_data(products, start_time, stop_time)

    anisotropy = tperp / tpara
    Pperp = tperp * n * 1e6
    b = interpolate(tperp, b)
    betaperp = Pperp * cst.mu_0 * cst.e * 2 / (b["Bt"] * 1e-9) ** 2
    mirror = betaperp * (anisotropy - 1)
    return mirror
```

It does three things:

1. It asks Speasy for the four products, over the time range SciQLop gives.
2. It puts the magnetic field on the time steps of the temperature, then applies the formula.
3. It returns the result, a `SpeasyVariable`.

Now tell SciQLop about it:

```python
mirror_mode_threshold_vp = create_virtual_product(
    "mms_vprods/mms1/mirror", mirror_mode_threshold,
    VirtualProductType.Scalar, labels=["Mirror mode threshold"])
```


From now on, SciQLop knows about our virtual product. It is registered in the product tree at the path `mms_vprods/mms1/mirror`. The arguments to `create_virtual_product` are:

- `"mms_vprods/mms1/mirror"` : the path in the product tree where the virtual product will be accessible
- `mirror_mode_threshold` : the Python function SciQLop needs to call to compute this virtual product
- `VirtualProductType.Scalar` : the type of virtual product, here it is a scalar but you can also compute vectors (`VirtualProductType.Vector`), any number of components (`VirtualProductType.MultiComponent`) or spectrograms (`VirtualProductType.Spectrogram`)
- `labels=["Mirror mode threshold"]` : the legend SciQLop will show on the plot. A scalar needs one label, a vector three, a multi-component product one per component. A spectrogram takes none.


Your product is now in the Products tab. Here it is on the second plot, between the magnetic field and the density:

![[vp_mirror_plot.png|The virtual product in the Products tab, and plotted between the magnetic field and the ion density]]

## Let SciQLop fetch the inputs

Our function fetches its own data with `spz.get_data`. You can instead declare the inputs in its signature. Annotate a parameter with `Depends("<product path>")`. SciQLop then fetches that product over the requested interval and passes it in.

```python
from typing import Annotated
from SciQLop.user_api.virtual_products import Depends

MOMS = "speasy//cda//MMS//MMS1//DIS//MMS1_FPI_FAST_L2_DIS_MOMS"
FGM = "speasy//cda//MMS//MMS1//FGM//MMS1_FGM_SRVY_L2"

def mirror_dep(start: float, stop: float,
               tpara: Annotated[SpeasyVariable, Depends(MOMS + "//mms1_dis_temppara_fast")],
               tperp: Annotated[SpeasyVariable, Depends(MOMS + "//mms1_dis_tempperp_fast")],
               n: Annotated[SpeasyVariable, Depends(MOMS + "//mms1_dis_numberdensity_fast")],
               b: Annotated[SpeasyVariable, Depends(FGM + "//mms1_fgm_b_gse_srvy_l2", pad=30.0)],
               ) -> SpeasyVariable | None:
    b = interpolate(tperp, b)
    betaperp = tperp * n * 1e6 * cst.mu_0 * cst.e * 2 / (b["Bt"] * 1e-9) ** 2
    return betaperp * (tperp / tpara - 1)

create_virtual_product(
    "mms_vprods/mms1/mirror_dep", mirror_dep,
    VirtualProductType.Scalar, labels=["Mirror mode threshold"])
```

A few details:

- The paths are product-tree paths, with `//` between levels, like the ones you drag from the tree.
- `pad=30.0` widens the fetch by 30 s on each side. Here it keeps the interpolation backed by data at both edges of the window. It also takes a `timedelta`.
- When an input has no data, SciQLop skips the call and the product shows nothing.

>[!tip] Going further
>- The `%%vp` cell magic lets you define a virtual product directly from a notebook cell, with hot reload when you re-run the cell. A return annotation such as `-> Scalar["Mirror mode threshold"]` or `-> Vector["Bx", "By", "Bz"]` sets the type and the labels.
>- Since v0.12, keyword arguments with default values on your callback become interactive **knobs** (sliders, spinboxes, choices). They show in the **Adjustable inputs** section of the Properties panel — perfect for thresholds and tunable parameters.
>- Both are demonstrated in the tutorial notebooks bundled with SciQLop (see the welcome page).

> [!watch]- Watch: write a virtual product in a notebook
> ![[write-a-virtual-product.svg|In a notebook, run a cell that starts with %%vp and defines a function of start and stop. The function becomes a product in the Products pane, under its own name: drag it onto a panel to plot it.]]

> [!watch]- Watch: change the inputs of a virtual product
> ![[tune-a-virtual-product.svg|Open the Properties pane with its icon on the left edge and pick the curve. Each keyword argument with a default is listed under Adjustable inputs: change one and the curve is computed again.]]

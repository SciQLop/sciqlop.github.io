---
title: AI assistant
description: Ask in plain words and let an AI assistant find products, make plots and write notebooks inside SciQLop.
---
You can ask SciQLop for a plot in plain words. An assistant finds the products, builds the panel, looks at the result and
corrects it.

![[11-ai-assistant-dock.png]]

# Set it up

The assistant comes as a plugin, one per AI service. You need an account with that service.

1. Open **Tools › Plugin Store** and install one of them.
2. Open the **Agents** tab, on the left side of the window.
3. Sign in when asked.

| Plugin | What you need |
|---|---|
| **Claude** | A Claude account (Pro, Max, Team or Enterprise). You sign in from SciQLop; no API key. |
| **GitHub Copilot** | A Copilot subscription. You sign in with GitHub. |
| **opencode** | The opencode program, which SciQLop offers to install, and an account with one of the services it supports. |
| **Kimi** | The Kimi Code program and an account. |
| **Albert** | Access to Albert, the AI service of the French administration. |

With several installed, choose one in the list at the top of the tab.

# Things to ask

- *Plot the magnetic field and ion density of MMS1 around the magnetopause crossing of 16 October 2015.*
- *Which products give the solar wind speed at L1 in 2003?*
- *Mark every interval of this panel where the density is above 10 cm⁻³, in a new catalog.*
- *Write a virtual product for the plasma beta, and check it on this interval.*
- *Why is this plot empty?*

The assistant sees what you have open: "this panel" works. Say which mission, time and quantity you want. When
something important is missing, it asks.

# What it is allowed to do

The assistant can always read: search products, look at your panels, take a screenshot of them. For anything that
changes your session, such as making a plot, running code or editing a notebook, the chat's settings give you the choice:

| Setting | What happens |
|---|---|
| **Read-only** | It can only look and answer. |
| **Ask before changes** (default) | It asks you before each change. |
| **Auto-approve** | It goes ahead without asking. |

In 0.14, they are called **No writes**, **Confirm writes** and **Yolo**.

> [!warning] Check the science
> An assistant can pick the wrong product, frame or unit, and sound sure of itself. Read the product names and the code
> it wrote before you use a result. What you type, and what the assistant reads, is sent to the service you chose.

# After a crash

SciQLop keeps a log of each session. At the start that follows a crash, it offers to let the assistant read the log and
draft a bug report. You read it before anything is sent.

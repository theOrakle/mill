# Mill for Home Assistant

<p align="center">
  <img src="assets/mill.svg" alt="Mill" width="120" />
</p>

Home Assistant integration for Mill food recycler.

It signs in to your mill.com account (cloud polling every 5 minutes) and creates a device per food recycler. Each device gets a Dry & Grind switch, a lid-lock setting, sensors for bucket contents, grinder state, cycle end time, carbon filter status and hours, and energy use, and binary sensors for lid, bucket, charcoal filter replacement and connectivity.

> [!NOTE]
> This integration uses the `mill` domain, which Home Assistant also uses for its built-in [Mill](https://www.home-assistant.io/integrations/mill/) integration for Mill heaters. Installing this one replaces the built-in one, so Home Assistant asks you to confirm. If you control Mill heaters through the built-in integration, don't install this one.

<!-- ha-marketplace:exclude-start -->
# Installation

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=theOrakle&repository=mill&category=integration)

The button above opens this repository in your Home Assistant. On Home Assistant 2026.10 or older it opens HACS instead, if you have it installed.

## Marketplace (Home Assistant 2026.11 and newer)

Home Assistant 2026.11 replaced HACS with the built-in Marketplace. This integration is not in the Marketplace catalog, so you add it from its GitHub link first.

1. Go to **Settings** → **Marketplace**. The first time, accept the community-content warning (**I understand the risks and agree** → **Continue**).
2. Select **Add from link** in the upper-right corner.
3. Enter `theOrakle/mill` under **GitHub link** and select **Add**. If you haven't connected GitHub yet, Home Assistant asks you to connect it first.
4. Open **Mill** and select **Install**.
5. Check the version and select **Install** again. Tick **I understand this replaces the built-in integration** when asked (see the note above).
6. Select **Restart Home Assistant**, then continue with [Configuration](#configuration).

Already installed Mill through HACS? You don't need to do anything. Home Assistant moved it to the Marketplace when you updated to 2026.11, and it keeps receiving updates.

<details>
<summary>HACS (Home Assistant 2026.10 and older)</summary>

1. Open **HACS**.
2. Click the three-dot menu (⋮) in the top right corner and select **Custom repositories**.
3. Enter `https://github.com/theOrakle/mill` under _Add custom repository URL_, select **Integration** as the _Type_, and click **Add**.
4. Close the _Custom repositories_ window.
5. Search for **Mill**, open it, and click **Download**.
6. Restart Home Assistant, then continue with [Configuration](#configuration).

</details>

## Manual installation

1. Download or clone this repository.
2. Copy the **custom_components/mill** folder into the **custom_components** folder of your Home Assistant configuration directory.
   - An easy way to do this is using the [Samba add-on](https://www.home-assistant.io/getting-started/configuration/#editing-configuration-via-sambawindows-networking), but feel free to do so however you want.
3. Restart Home Assistant, then continue with [Configuration](#configuration).

A manual install doesn't tell you when a new version is out, and you repeat these steps for every update. Installing through the Marketplace gives you an update entity, so new versions show up under **Settings** → **Updates**.
<!-- ha-marketplace:exclude-end -->

# Configuration

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=mill)

There is a config flow for this integration. After installing it and restarting Home Assistant:

1. Go to **Settings** → **Devices & services**
2. Click **+ Add integration** (bottom right) to set up a new integration
3. Search for **Mill** and click on it
4. You will be guided through the rest of the setup process via the config flow

# Updating

New versions show up under **Settings** → **Updates**. Install the update and restart Home Assistant.

# Actions

This integration does not provide any actions. Control devices through the entities it creates (for example with the standard `switch`, `light`, `select` or `climate` actions).

# Removing the integration

1. Go to **Settings** → **Devices & services**, open **Mill**, click the three-dot menu (⋮) next to the entry and choose **Delete**. The Mill account entry, its devices and its entities are removed.
2. Remove the integration's files:
   - **Marketplace:** Home Assistant asks _Also uninstall Mill?_ right after the delete. Select **Uninstall**. If you chose **Keep**, go to **Settings** → **Marketplace**, open **Mill**, click the three-dot menu (⋮) and choose **Uninstall**.
   - **HACS (Home Assistant 2026.10 and older):** open **HACS**, find **Mill**, click the three-dot menu (⋮) and choose **Remove**.
   - **Manual install:** delete the **custom_components/mill** folder.
3. Restart Home Assistant.

---

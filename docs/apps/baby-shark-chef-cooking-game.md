<!-- HEADER_START -->
# <img src="../../assets/icons/kr.co.smartstudy.bbschefgame_android_googlemarket.png" width="36" height="36" align="top" alt=""> Baby Shark Chef Cooking Game

![version](https://img.shields.io/badge/version-4.04-2563eb?style=for-the-badge&labelColor=0d1117) ![patches](https://img.shields.io/badge/patches-2-14b8a6?style=for-the-badge&labelColor=0d1117) ![file](https://img.shields.io/badge/file-XAPK-0ea5e9?style=for-the-badge&labelColor=0d1117) ![menu](https://img.shields.io/badge/menu-Home%20screen%20shortcut-6e7681?style=for-the-badge&labelColor=0d1117)

[← All apps](../../README.md#apps)&nbsp;&nbsp;•&nbsp;&nbsp;`kr.co.smartstudy.bbschefgame_android_googlemarket`&nbsp;&nbsp;•&nbsp;&nbsp;[v3.10.0](https://github.com/xhyxfxxc/lynx-patches/releases/tag/v3.10.0)

**🎯 Supported versions:** `4.04`
<!-- HEADER_END -->

## Features

| Feature | What you get |
|---|---|
| 🚫 **No ads** | Banners, full-screen ads and app-open ads never load. The game is told, like any ad network would tell it, that there is no ad to show. |
| 🎁 **Instant rewards** | A button that offers a bonus for watching a video gives the bonus straight away. No video plays: the game is told the video was watched to the end. |

The patches only touch ads: billing and the Pinkfong membership (the paid subscription) are left exactly as they were, and nothing paid is unlocked.

**Where Lynx Patches lives:** the game has no settings page that a patch can add a row to. Long press the Baby Shark Chef Cooking Game icon on your home screen and choose Lynx Patches.

## How-to

### Patch the game

1. Download the **XAPK** of version 4.04 (the Google Play release: the base APK plus its splits).
2. Patch it with Morphe and keep **Hide ads (Pinkfong)** and **Skip rewarded ads (Pinkfong)** ticked (on by default).
3. Install the result.

## What to expect

- **Ads are blocked before they are requested.** Every ad load goes through one place in the game's Google ad code. It is answered with "no ad available" straight away, so the request never reaches Google AdMob and the ad networks behind it (Unity Ads and Liftoff) are never asked either.
- **Rewards come without a video.** The game is told an ad loaded, then that it was shown, the reward was earned and it was closed, so it gives the reward at once. Untick **Skip rewarded ads (Pinkfong)** when patching to leave those buttons as they were; with Hide ads on they then find no video and give no bonus.
- **The More apps button stays.** It is Pinkfong's own list of its games, not an ad network, so the patch leaves it as it is.
- **A game update can break it.** The patches are written for version 4.04. Another version is offered as experimental and is checked when you patch.

## FAQ

**Does this unlock the Pinkfong membership or paid content?**
No. Billing and the membership are not touched. The patches remove ads and skip the reward videos only.

**Which file do I download?**
The **XAPK** for version 4.04.

## Patches

<!-- PATCHES_START -->
| 💊&nbsp;Patch | 📜&nbsp;Description | ⚙️&nbsp;Options |
|---|---|---|
| **Hide ads (Pinkfong)** | Removes the ads of Pinkfong and Baby Shark kids games (Google AdMob with Unity Ads and Liftoff): banners, full-screen ads and app-open ads never load. |  |
| **Skip rewarded ads (Pinkfong)** | Gives the reward of a "watch a video" button straight away, without playing an ad: the game is told the ad was watched to the end. |  |
<!-- PATCHES_END -->

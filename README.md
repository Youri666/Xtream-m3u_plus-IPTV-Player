![GitHub all releases](https://img.shields.io/github/downloads/Youri666/Xtream-m3u_plus-IPTV-Player/total?color=blue&label=Total%20Downloads&logo=github)
![GitHub Release](https://img.shields.io/github/v/release/Youri666/Xtream-m3u_plus-IPTV-Player?label=Latest%20Stable&logo=github)
![GitHub License](https://img.shields.io/github/license/Youri666/Xtream-m3u_plus-IPTV-Player?label=License&logo=github)
![GitHub stars](https://img.shields.io/github/stars/Youri666/Xtream-m3u_plus-IPTV-Player)

# FREE OPENSOURCE M3U/XTREME IPTV PLAYER

This free and open-source IPTV player, built with Python and PyQt5, provides a simple and easy-to-use experience across Windows, macOS, and Linux. Its interface is intentionally lightweight and practical, focusing on useful features and straightforward navigation rather than heavy visual effects or unnecessary complexity.

It supports Xtream Codes accounts, including credential extraction from Xtream M3U Plus `get.php` URLs. Generic M3U playlist files and URLs are not supported as account sources.

[**View all releases**](https://github.com/Youri666/Xtream-m3u_plus-IPTV-Player/releases)

**Downloading a macOS DMG?** The release builds are distributed without a Developer ID signature or Apple notarization. If macOS blocks the app on first launch, follow the [macOS installation and first-launch steps](#install-and-open-on-macos).

# Features

- **Windows, macOS, and Linux support**
- **Xtream account support:** Sign in manually or extract credentials from an Xtream M3U Plus `get.php` URL.
- **Independent account profiles:** Keep favorites, hidden categories, content tabs, EPG offsets, tab layout, startup tab, and cached catalogs separate for each provider.
- **Live TV, Movies, and Series:** Browse large categorized catalogs with search, per-list sorting, item counts, multi-selection, detailed information, and customizable favorite order.
- **EPG:** View program schedules and expandable descriptions with an account-specific time offset.
- **History and playback resume:** Return directly to recently played content, resume supported media, and automatically remove unavailable entries.
- **Internal VLC player:** Navigate playlists, seek, change volume or speed, select audio and subtitles, use fullscreen, and optionally continue automatically to the next item.
- **External player support:** Open content in VLC, SMPlayer, or another installed media player.
- **TMDB metadata:** Optionally fill missing Movie and Series details, posters, and trailers with a personal API Read Access Token.
- **Link and M3U export:** Export individual items, multiple selections, or categories as copied URLs, readable text files, or M3U playlists, with safeguards for large provider requests.
- **Personalized interface:** Reorder tabs, choose the startup tab, resize columns, and use Light, Dark, or System themes.
- **Update notifications:** Check manually or automatically for stable releases; beta builds can also follow newer beta versions.
- **Cross-platform build scripts:** Create Windows, macOS, and Linux packages from isolated local Python environments.

### Recommended media players

For the best experience, install [VLC media player](https://www.videolan.org/vlc/). VLC is required for the **Internal Player** and is the highly recommended option.

On a Mac with Apple Silicon, install the **Universal version of VLC** and place
`VLC.app` directly in `/Applications`. The Universal package contains both Intel
and Apple Silicon libraries and avoids architecture compatibility errors with
the Internal Player.

For external playback, the following players are supported:

- [VLC media player](https://www.videolan.org/vlc/) (recommended)
- [SMPlayer](https://www.smplayer.info/)

# User Guide

- [Install and open on macOS](#install-and-open-on-macos)
- [Main interface](#main-interface)
  - [Custom categories](#custom-categories)
  - [Switching accounts](#switching-accounts)
  - [Exporting links and M3U playlists](#exporting-links-and-m3u-playlists)
- [History tab](#history-tab)
- [Info tab](#info-tab)
- [Settings](#settings)
  - [IPTV accounts](#iptv-accounts)
  - [Content](#content)
  - [Window behavior](#window-behavior)
  - [Sorting](#sorting)
  - [Media player](#media-player)
  - [Advanced settings](#advanced-settings)
  - [Updates](#updates)
- [Internal player](#internal-player)
  - [Keyboard shortcuts](#keyboard-shortcuts)

## Install and open on macOS

1. Open the DMG and drag `IPTV Player.app` onto the **Applications** shortcut.
2. Open **IPTV Player** from **Applications**.

If macOS blocks the launch and you trust the copy you downloaded:

1. Dismiss the alert.
2. Open **System Settings → Privacy & Security**, scroll down to **Security**, and click **Open Anyway** for IPTV Player.
3. Confirm the prompt and authenticate if macOS asks you to.

**Open Anyway** is available for about an hour after the blocked launch. macOS saves an exception for this app. [Apple's first-launch instructions](https://support.apple.com/en-us/102445)

## Main interface

The main interface is organized into six tabs: **Live**, **Movies**, **Series**, **History**, **Info**, and **Settings**.

Tabs can be reordered by dragging them. Their order is saved independently for each IPTV account. The tab shown at startup can be selected with **Default tab** under **Settings → Content**, including an option to restore the last selected tab.

The **Live**, **Movies**, and **Series** tabs all use the same three-column layout:
- **Left column:** categories
- **Middle column:** items available in the selected category
- **Right column:** information about the currently selected item

Double-click an item in the **middle column** to play a channel, movie, or episode. You can also select it and click the **Play button beside the title in the right column**. In Series, this button appears only at the episode level; double-click a series and then a season to browse their episodes.

You can navigate through the first two columns with the **Up/Down arrow keys** and use **Enter** to open or select an item.

Both the category and content lists include a **search bar**, a **clear search** button, and a **filter** button.  
The first column also includes a **Categories** button that lets you choose which categories are visible.

![Main interface showing the common three-column layout used by Live, Movies and Series](screenshots/main-interface.png)

### Custom categories

Custom categories can be created independently for **Live**, **Movies**, and **Series**. They are stored separately for each IPTV account and appear between **Favorites** and the categories supplied by the provider.

Use the add button next to **Categories** to create an empty custom category.

![Creating a custom category](screenshots/custom-category-create.png)

To organize content, select one or more items in the middle column and right-click the selection. Open **Custom categories** to add the selected items to an existing category or remove them from a checked category. **Create custom category…** creates a new category and immediately adds the selection to it.

Use **Ctrl** or **Shift** on Windows and Linux, or **Command (⌘)** or **Shift** on macOS, to select multiple items.

![Assigning selected content to a custom category or creating a new category](screenshots/custom-category-assignment-menu.png)

Right-click a custom category to rename or delete it. The same menu can also copy or export the category contents.

![Managing and exporting a custom category](screenshots/custom-category-management-menu.png)

When **Default order** is selected and the content search is empty, items inside a custom category can be reordered by dragging them.

### Switching accounts

When two or more IPTV accounts are configured, an account selector appears above the tabs for quick switching. It remains hidden when only one account exists.

Open the account selector and hover over an account to see its last known host, timezone, status, expiry, connection limit, active connections and refresh time. Opening the selector refreshes metadata for all accounts in the background, without loading their catalogues. Cached information stays visible while loading. Repeated openings are limited to one request per account every 30 seconds; hovering does not send requests. Active connections are the last recorded value, not a live count. Accounts without cached information show a loading message until their metadata arrives.

Under **Settings**, use **IPTV accounts** to add, edit, or remove accounts, **Startup account** to choose which one is loaded when the application starts, and **Active account** to switch the account currently in use.

![Account selection and startup account settings](screenshots/account-selection.png)

### Exporting links and M3U playlists

Right-click a category or an item to:

- copy its direct download URL to the clipboard;
- save a readable text file with titles and URLs;
- create an M3U playlist that can be opened in VLC, SMPlayer, or another compatible player.

To select and export multiple categories or items, use **Ctrl** or **Shift** on Windows and Linux, or **Command (⌘)** or **Shift** on macOS. Right-clicking an item outside the current selection replaces the selection with that item.

Selecting **All** takes priority over any other selected category. Complete `All` exports and large Series selections are protected by the limits configured under **Settings → Advanced settings → M3U export**.

![Export context menu](screenshots/export-context-menu.png)

## History tab

The **History** tab keeps track of recently viewed content and separates it into **Live**, **Movies**, and **Series**.

The **Last viewed** and **Title** columns automatically fit their displayed
contents, including episode titles when a series is expanded. A small margin
separates dates from titles. The Title column fills any remaining panel width
when its contents are shorter. Horizontal and vertical scroll bars appear only when
the contents exceed the available space. The three panels keep an equal share of
the window width.

Each section shows the **last viewed date/time** and the corresponding **title**, making it easy to find content that was previously opened.

**Series episodes are grouped under one expandable row per series**, showing the series title and its latest viewing date/time. Click the arrow to see the episodes retained in History. **Double-click the series row**, or press **Enter**, to return to its latest episode. **Double-click an episode row**, or press **Enter**, to return to that specific episode. This selects the episode without starting playback.

The maximum number of history entries is configurable in **Advanced Settings**. The default value is **50 items per content type**. For Series, this limit counts individual episodes, not groups.

History is stored independently for each IPTV account. **A single click selects an entry; double-clicking it or pressing Enter opens its original tab and category**, then selects the corresponding channel, movie, or episode. To start playback, double-click the selected item in the middle column or click its Play button. The Internal Player can resume partially watched content from its saved position. If an item is no longer present in the provider catalog, its obsolete entry is automatically removed from History.

![History tab showing recently viewed Live, Movies and Series content](screenshots/history-tab.png)

Right-click a series row and choose **Remove series from History** to remove all of its retained episodes. Expand the series and right-click an episode to remove only that episode. Confirmation is required.

History entries can be removed individually or in groups. Use **Ctrl** on Windows and Linux or **Command (⌘)** on macOS to select individual entries, and **Shift** to select a range. Right-click the selection and choose **Remove from History**. A confirmation is required before the selected entries are deleted.

![Removing selected entries from History](screenshots/history-context-menu.png)

## Info tab

The **Info** tab displays information about the currently selected IPTV account.

Account information is refreshed automatically when the tab is opened. Use **Refresh Info** to update it manually or **Refresh Catalog** to reload the active account's catalogue. **Refresh Catalog** performs the same action as the refresh button next to **Active account** in **Settings**.

**Last refreshed** shows when the account information was last retrieved. **Catalog last updated** shows the date and local time of the active account's last successful catalogue update. Loading the JSON cache preserves its original fetch date, and a failed catalogue refresh keeps the previous date.

The refresh interval can be configured in **Advanced Settings**. To avoid unnecessary requests, the information is only refreshed while the **Info** tab is actually being viewed.

![Info tab showing account information and refresh controls](screenshots/info-tab.png)

## Settings

The **Settings** tab groups the main application preferences, including IPTV accounts, visible content, appearance, sorting, media player selection, advanced options, and update settings.

![Main Settings tab](screenshots/settings-main.png)

### IPTV accounts

The **IPTV accounts** button opens the account manager, where accounts can be added, edited, or removed.

![IPTV account manager](screenshots/iptv-accounts.png)

Two account input methods are available:

- **Manual/Xtream entry:** enter the server URL, username, password, and stream URL formats manually.
- **Xtream M3U Plus URL:** paste an Xtream `get.php` URL and let the application extract the required credentials. Generic M3U playlist files and URLs are not supported.

![Manual Xtream account configuration](screenshots/add-account-xtream.png)

![M3U_plus account configuration](screenshots/add-account-m3u-plus.png)

New Xtream accounts start with **Auto-detect** for **Live URL format**. Click **Test connection** or **OK** to check your credentials and try the built-in formats on a small sample of live channels. The first confirmed format fills the editable field. If no format can be confirmed, use the settings button to choose a preset or enter a custom format.

![Live URL format menu with automatic detection and manual presets](screenshots/live-url-format-presets.png)

Use **Test Live URL format** to check the selected preset or a custom format against a small sample of live channels. If the field is set to **Auto-detect**, the button tries the built-in formats and fills in the first one it confirms.

Each account can use its own **EPG time offset** to correct schedule times by up to 12 hours in either direction. Use **Test connection** to validate the credentials and account status before saving, without downloading the full provider catalog.

- **Account User-Agent:** In **IPTV accounts**, add or edit an account and use the settings button to prefill **Default (recommended)** or **VLC**, or enter a custom value directly. The field always remains editable. Existing accounts retain their previously configured value. **Test connection** uses the selected value.

The **Startup account** selects which account should be loaded when the application starts. The **Active account** can be used to switch immediately between configured IPTV accounts.

**My Live TV doesn't work, but Movies and Series do. How can I fix this?**

Some IPTV providers require a different URL format for LIVE streams.
Existing accounts keep their saved format. If live channels stop working after your provider changes its URL format, edit the account, select **Auto-detect** from the settings menu beside **Live URL format**, and click **Test connection**. You can also choose a preset or enter a custom format directly.

If none of these formats work, please open an issue on the v3 repository: [Issues](https://github.com/Youri666/Xtream-m3u_plus-IPTV-Player/issues)

### Content

The **LIVE**, **Movies**, and **Series** options control which content sections are displayed. Disabled content types are also hidden from related parts of the application, such as History.

The **History** and **Info** options hide or show their tabs independently, without
reloading the provider catalogue. Hiding History does not stop recording viewed
items or playback positions, and does not disable playback resume. These choices
are saved per IPTV account, alongside the content options. All five options appear
in this order: **LIVE**, **Movies**, **Series**, **History**, **Info**.

The **Default tab** setting selects the tab opened for each IPTV account. Choose **Last selected tab** to restore the most recently used tab for that account.

Only visible tabs can be selected as the default. If the chosen tab is hidden,
the application falls back to a visible tab. **Settings** always remains available.

### Window behavior

**Keep on top** keeps the main window above other windows.

![Content and appearance](screenshots/content-appearance.png)

The theme can be set to:

- **System:** follows the operating system appearance
- **Light**
- **Dark**

![Content and appearance Dark Theme](screenshots/content-appearance-dark.png)

### Sorting

The default sorting behavior can be configured under **Settings → Sorting**:

New installations use **Remember per list**, with **Default order** for lists
without a saved preference. Existing saved settings are preserved.

- **Default order:** Regular categories follow the order provided by the IPTV provider. **Favorites** and custom categories use the user's custom order.
- **A → Z:** Sort items alphabetically in ascending order.
- **Z → A:** Sort items alphabetically in descending order.
- **Remember per list:** Each category and content list remembers the sorting mode selected from its own sorting button.

When a Favorites or custom category list uses **Default order** and its search field is empty, items can be reordered by dragging them in the middle column. The custom order is saved independently for each IPTV account and content type.

Manual drag-and-drop ordering is available in Favorites and custom categories. It is disabled while the list is sorted alphabetically or filtered by a search, because the displayed order is then temporary.

![Sorting](screenshots/sorting.png)

The middle-column sorting menu also offers **Rating: highest first** and
**Rating: lowest first** for Movies and the top-level Series list. Only ratings
already supplied in the provider catalogue are used; this makes no additional
provider or TMDb requests. Missing, zero, or invalid ratings appear at the end in
either direction. Equal-rated and unrated titles keep their original list order.
Providers' `rating_5based` values are converted to the ten-point scale when the
standard `rating` field is unavailable. These choices are saved per list when
**Remember per list** is selected.


### Media player

The recommended option is the built-in **Internal VLC** player, which uses the VLC engine installed on the computer.

To use an external player, select **External player**, then use **Browse** to choose its executable. The selected path is retained when switching between internal and external playback, and the active player is identified in the Settings panel. VLC and SMPlayer receive the media title when supported.

The internal player has its own configurable options:

![Internal player settings](screenshots/internal-player-settings.png)

These settings control seek, volume, and playback-speed steps, preferred audio and subtitle languages, and what should happen when opening media that was previously started. They also include:

- **Automatically play the next item:** continue through the current playlist without manual input.
- **Play next item:** start the next item at the end or up to 300 seconds before the current item finishes, allowing final credits to be skipped.
- **Network buffer:** adjust VLC network caching for streamed media.

When **Previously started media** is set to **Ask**, the player can offer to **Resume**, **Restart**, or **Cancel** playback.

### Advanced settings

![Advanced settings](screenshots/advanced-settings.png)

Advanced settings provide additional control over:

- **General network:** Configure the connection and read timeouts used for provider requests.
- **Provider:** Enable automatic account information refresh and choose its interval. Refreshes only run while the Info tab is visible.
- **Provider catalog cache:** Reuse locally cached Live, Movie, and Series catalogs to reduce loading time and provider requests. The active account catalogue refreshes automatically when its configured cache lifetime expires, including while the application remains open. Failed automatic refreshes wait five minutes before retrying. Use the refresh button beside **Active account** in Settings to refresh manually; it is disabled without an active account or while a load is running. Manual retries remain available after an error.
- **LIVE stream status:** Enable availability checks for the selected Live channel and configure their timeout and retry count.
- **Diagnostics:** Enable detailed logging when troubleshooting the application.
- **History:** Choose how many recent entries are retained for each content type or clear the active account's history.
- **M3U export:** Control potentially large exports. Complete `All` category exports are disabled by default. Complete-Series exports are limited to 10 series because each series requires a separate provider request.
- **TMDB metadata:** Enter a personal [API Read Access Token](https://developer.themoviedb.org/docs/authentication-application) to fill missing Movie and Series details, posters, and trailers. Provider posters retain priority; when one is missing, TMDB supplies a higher-resolution `w780` poster when available. Select the language used for metadata; missing localized fields fall back to English. Use **Test connection** to validate the token before saving. The inline state changes from **Testing…** to **OK** or **Failed**, with a detailed result message.

Increase the M3U export limits only when you know that your provider accepts the additional requests.

> [!WARNING]
> **Large Series exports may trigger provider rate limiting or an account ban.**

Use **Restore Defaults** to reset every option shown in this window. Changes are applied when **Save** is selected.

This product uses the TMDB API but is not endorsed or certified by TMDB.

### Updates

The application can check for new releases manually with **Check for updates**, or automatically when **Auto check for updates** is enabled. Enable **Receive beta updates** to include prerelease versions in both types of checks.

When **Receive beta updates** is disabled, only stable releases are offered. It is enabled by default on beta builds and disabled by default on stable builds. A stable release with the same version number always replaces its beta.

![Updates](screenshots/updates.png)


## Internal player

The built-in **Internal Player** provides direct playback using the installed VLC engine.

The button in the upper-left corner shows or hides the playlist panel. Its content follows where playback was started: for example, launching an episode from a Series season makes the other episodes from that season available for quick navigation. The panel also includes a filter field.

Click a playlist item once, or press Enter on the selected item, to start playback.
The panel then closes automatically unless it is pinned open.

Playback controls provide previous/next navigation, play/pause, seeking, playback speed, volume, audio track selection, subtitles when available, and fullscreen mode.

For LIVE channels, pausing changes the **LIVE** indicator to **DELAYED**. Playback remains marked as delayed after resuming. DELAYED uses the active theme’s accent colour without underlining. Click **DELAYED** (or focus the link with Tab and press Enter) to reload the same channel and return to live without a resume prompt. The playlist selection is preserved. Reopening the stream takes its normal loading time; no estimated delay or timeshift navigation bar is shown.

If a LIVE stream ends unexpectedly, the player shows **Reconnecting…** and makes one attempt to reopen the same channel after a short delay. Startup is limited to 30 seconds. If the attempt fails or the stream ends again before 30 seconds of stable playback, it shows **Stream interrupted. Press Play to retry.** The automatic retry becomes available again only after stable playback. Pausing, closing the player or selecting another channel cancels a pending attempt.

The **Programme information** button beside **Info** displays the current LIVE programme and its EPG description, or the synopsis of the film or episode being played. When an episode synopsis is unavailable, a series synopsis is shown with an explicit label if the provider supplies one. Missing information is indicated clearly.

The programme panel follows changes made from the player's playlist, including automatic next-episode playback. LIVE programme selection updates locally each second while the panel is open. The main LIVE schedule also removes ended programmes automatically. Both views share EPG data and renew it when a programme ends; empty schedules or failed requests are retried no more than once per minute. Information already loaded in the main application is reused where available; this feature makes no additional TMDb requests. **Info** continues to show technical stream details. Both views share the same panel and work in windowed and fullscreen modes. The panel automatically fits its contents, growing up to the available video area; scrollbars appear only when needed. Selecting an episode in the main Series view also displays its synopsis, with the series synopsis used as a fallback.

Use **Ratio** to select **Auto**, **16:9**, **4:3**, **1:1**, **16:10**, **2.21:1**, **2.35:1**, **2.39:1** or **5:4**. Auto uses the stream’s original display proportions; forced formats can correct incorrectly signalled videos. The choice is remembered across streams and application restarts, and applies in both windowed and fullscreen modes. It changes the video proportions; window resizing is controlled separately by the lock button.

The **lock button** beside Ratio keeps the window’s video area in the selected display proportions when resizing from an edge or corner. While dragging, playback pauses temporarily and the final proportions are applied when the mouse button is released. Playback resumes only if it was running before the resize. A LIVE channel that was playing directly is reopened at the live edge after resizing; an existing delayed or paused state is preserved. It is **enabled by default**, and its state is remembered. Auto uses the video’s display ratio, including non-square pixels when libVLC 3 reports them. If that information is unavailable, the window is left unchanged until a ratio is known.

Changing streams or Ratio preserves a reference for the longest video dimension, avoiding progressive shrinking when switching back and forth between formats. The window is fitted to the available screen where layout minimums allow it. Opening or closing the playlist does not resize the window; black bars are allowed while the list is open. The lock is inactive in fullscreen or maximized mode, while Ratio still controls the video image. Unlocking permits free window resizing without stretching the image beyond the chosen video format.

Click the playlist position counter (for example **13 / 34**) to show or hide the existing playlist, just like the top-left playlist button.

During series playback, the main Series list follows the current episode and season, preserving the originating category (including Favorites) when available. This also applies to Next/Previous and automatic episode advancement. Synchronization does not change the visible tab, start another stream or display a resume prompt. When returning to Series after closing the player, the last played episode is selected and scrolled into view.

Mouse-wheel seeking accumulates steps and applies the target **one second after the last wheel movement**. The temporary feedback popup remains visible for **1.8 seconds after the last action**.

The internal playlist adjusts its width to the displayed titles, up to 60% of the player width. Longer titles remain accessible with horizontal scrolling. In windowed mode, opening the playlist temporarily reduces the space available for video without resizing the player window.

The **Information** button displays technical details reported by VLC for the current stream, including its protocol, input bitrate, video resolution and frame rate, and the available audio and subtitle tracks. Select the button again to hide the panel.

- Drag the progress bar with the left mouse button to move backward or forward.
- Use the mouse wheel over the progress bar to seek in configurable steps. Multiple wheel movements are briefly accumulated to allow precise seeking.
- Use the mouse wheel over the video or playback controls to seek; use it over the volume control to adjust the volume.
- Use the mouse wheel over the playback-speed controls (`−  1.00x  +`) to decrease or increase the speed by the configured step.
- During Live TV playback, **LIVE** is displayed instead of a playback position.
- Minimizing the player automatically pauses playback; restoring the window resumes it.
- Movies and episodes resume normally after a pause, including when the player was minimized. If VLC reports an error or the stream ends before the known end of the video, the player shows **Reconnecting…**, reopens the same stream and restores the last playback position without a Resume/Restart dialog. A normal ending and the configured early-next-episode threshold retain their usual behaviour. Recovery is limited to 30 seconds; a repeated interruption before 30 seconds of playback progress displays **Stream interrupted. Press Play to retry.** instead of advancing. When the duration is unavailable, an end cannot be classified reliably: the player stays on the current item and offers a manual retry.

### Keyboard shortcuts

- **Page Up / Page Down:** previous / next item
- **Left / Right Arrow:** seek backward / forward
- **Space:** play / pause
- **+ / -:** increase / decrease playback speed
- **Mouse wheel over the video or playback controls:** seek backward / forward
- **Mouse wheel over the volume control:** increase / decrease volume
- **M:** mute / unmute
- **I:** show / hide stream information
- **P:** show / hide programme information and synopsis
- **R:** cycle through video formats, including Auto (click Ratio to open the checked selection menu)
- **K:** lock / unlock window proportions (inactive in fullscreen or maximized mode)
- **A:** cycle through available audio tracks
- **S:** cycle through available subtitles
- **F:** toggle fullscreen

![Internal player showing the playlist and playback controls](screenshots/internal-player.png)


# What's new in v3

Version 3 reorganizes the application into clearer, reusable components and adds automated regression tests, safer configuration migrations, and more consistent behavior across Windows, macOS, and Linux. The v3.1 releases extend that foundation with account personalization, improved playback, richer metadata, and flexible export options.

| Area | Highlights |
|---|---|
| **Refactored and tested codebase** | The interface, provider access, configuration, storage, caching, themes, playback, and startup logic now use dedicated components. Automated tests cover the main workflows and bug fixes. |
| **Safer configuration and diagnostics** | Settings are written atomically and upgraded through configuration migrations. Network controls, privacy-conscious logging, clearer VLC installation diagnostics, and isolated build environments make the application easier to maintain and troubleshoot. |
| **Better multi-account support** | Each account keeps its catalogs, favorites, hidden categories, content tabs, EPG offset, tab order, startup tab, and last selected tab independently. The account selector provides quick switching without losing the current functional tab. |
| **Improved catalogs and navigation** | Live, Movies, and Series share consistent searching, per-list sorting, category counts, multi-selection, and stale-selection cleanup. Favorites can use a custom drag-and-drop order, and provider caching reduces repeated catalog downloads. |
| **Richer information panels** | Movie and Series descriptions use the available space more effectively, Live EPG descriptions are easier to read, and optional TMDB enrichment can fill metadata, posters, and trailers missing from the provider. |
| **Link and M3U export** | Context menus can export Live channels, Movies, Series, Seasons, Episodes, multiple selections, or categories as copied URLs, readable text files, or M3U playlists. Safety limits protect against excessive provider requests. |
| **Player improvements** | The Internal Player can resume media, pause when minimized, advance automatically, skip final credits, use configurable buffering, and seek by dragging or scrolling. External VLC and SMPlayer integration has also been improved. |
| **Interface and update improvements** | Themes and dialogs behave more consistently across supported systems, Advanced Settings uses a more accessible two-column layout, and beta builds can detect newer beta releases or the corresponding stable release. |


# How to compile the source code

All build scripts create a local `.venv`, update pip, and install or update
PyInstaller and the application dependencies within the version bounds in
`requirements-build.txt`. Already compatible indirect dependencies are retained.
The scripts check dependency compatibility before building and use only that
isolated environment.
An Internet connection is required the first time. Delete `.venv` to recreate it
after changing the installed Python version. No Python packages need to be
installed globally.

<details>
<summary><h3>Windows</h3></summary>

#### 1. Install Python 3

Install the latest Python 3 from [python.org](https://www.python.org/downloads/).

During installation:
- Use administrator privileges when appropriate.
- Add `python.exe` to the system `PATH`.

VLC must also be installed if you want to use the Internal Player.

#### 2. Build

Run:

```text
build_IPTV_Player_Win.bat
```

The generated files are written to the `dist` directory.

</details>

<details>
<summary><h3>MacOS</h3></summary>

#### 1. Install the required applications

- Install the latest Python 3 from [python.org](https://www.python.org/downloads/macos/).
- Install the latest VLC from [videolan.org](https://www.videolan.org/vlc/) in `/Applications`.
  On Apple Silicon Macs, use the **Universal** VLC package to avoid an
  architecture mismatch between IPTV Player and the installed libVLC library.
  Make sure that `VLC.app` is located directly in `/Applications`.

#### 2. Build the application

Run:

```bash
./build_IPTV_Player_macOS.sh
```

The build creates:

```text
dist/IPTV Player.app
dist/IPTV Player vx.x.x.dmg
```

The `.app` bundle can be used for local testing. The versioned `.dmg` package is intended for distribution.

#### 3. Install the application

Follow the [macOS installation and first-launch steps](#install-and-open-on-macos) with the DMG you built.

The build script removes PyInstaller's duplicate executable folder after the `.app` bundle has been created.

</details>

<details>
<summary><h3>Linux</h3></summary>

#### Build

Extract the source archive and open a terminal in the extracted folder. Run:

```bash
bash build_IPTV_Player_Linux.sh
```

The script checks for Python 3, creates an isolated `.venv` environment, installs
the application and build dependencies, and checks that the required modules can
be imported. The generated executable is written to `dist/IPTV_Player`.

If Python 3, `venv`, or pip is missing, install it using your distribution's package
manager and run the script again. Development packages are not required for every
installation; install them only if a dependency needs to be compiled from source.
If you compile Python yourself, enable shared-library support (`--enable-shared`).

Install VLC separately through your distribution's package manager to use the
Internal Player. The script installs the Python bindings, which do not include
VLC/libVLC itself.

</details>

# Build and publish a GitHub release

1. Merge the release changes into `main`. Check that `CURRENT_VERSION` in [iptv_player/constants.py](iptv_player/constants.py) matches the intended tag exactly, including the leading `v` and any beta suffix.
2. In **Releases → Draft a new release**, use **Choose a tag** to select the release tag. If the intended release commit is the tip of `main`, you can enter a new tag here and select `main` as its target. Add the title and release notes.
3. For beta tags such as `v3.2.3-beta` or `v3.2.3-beta2`, check **This is a pre-release**. For a stable release, leave the box unchecked. Click **Save draft**. The workflow needs both the saved draft and an existing Git tag. If the tag is missing from the workflow selector, verify it on the repository's **Tags** page and push it at the intended commit if needed.
4. In **Actions → Build release binaries → Run workflow**, select the release **tag**, check **Attach builds to the draft release for the selected tag**, and click **Run workflow**.
5. Wait for the four builds and **Attach binaries to draft release** to succeed. Open the draft and verify that **Assets** contains the Rocky Linux archive, Windows ZIP, macOS Apple Silicon DMG, and macOS Intel DMG. Each filename should include the release version.
6. Confirm the pre-release checkbox matches the intended release type, then click **Publish release**.

# Configuration migrations

`userdata.ini` records the version of its persisted-data schema:

```ini
[Application]
config_schema_version = 1
```

`config_schema_version` identifies the structure and meaning of the persisted data.

When a major or minor update changes that structure, the application can compare this number with `CURRENT_CONFIG_SCHEMA_VERSION` and apply every missing migration in order.

For example, schema 1 converts the former combined `VOD` option into independent LIVE, Movies, and Series options while preserving the user's previous choice.

This value is deliberately separate from `CURRENT_VERSION`. The application version is already compiled into the executable and is used by the GitHub update checker; storing it again in `userdata.ini` would be redundant. Most application releases do not change the configuration schema.

When adding a configuration migration:

1. Increment `CURRENT_CONFIG_SCHEMA_VERSION`.
2. Add an ordered `if stored_schema_version < N` block to `migrate_user_data_file()` in `iptv_player/config/migrations.py`.
3. Make the migration safe to run repeatedly and preserve existing user preferences.
4. Update the stored schema marker only after the migration blocks have completed.

The loader preserves a schema number newer than the current application understands. This prevents an older build from incorrectly marking a future configuration as an older schema.


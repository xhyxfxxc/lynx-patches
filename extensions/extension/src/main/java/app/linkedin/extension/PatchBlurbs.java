package app.linkedin.extension;

/** One plain-words line for each patch, shown on its Patch status card. */
final class PatchBlurbs {
    private PatchBlurbs() {}

    static String of(String name) {
        switch (name) {
            case "Remove ads and trackers":
                return "Stops the ad and tracking add-ons built into the app, and can block the advertising ID "
                        + "and turn off analytics.";
            case "Change package name":
                return "Installs the patched app next to the original instead of replacing it.";
            case "Anonymous profile viewing":
                return "Lets you look at profiles without showing up in their viewers.";
            case "Enable premium features (Splitwise)":
                return "Unlocks Splitwise Pro features.";
            case "Hide Pro ads and upsells":
                return "Hides the Pro offers and banners.";
            case "AMOLED black (Splitwise)":
                return "Pure black background in dark mode.";
            case "GmsCore support (Splitwise)":
                return "Lets the app sign in and work without Google Play services.";
            case "Enable premium features (Truecaller)":
                return "Unlocks Truecaller Premium features.";
            case "Hide ads (Truecaller)":
                return "Removes ads from the app.";
            case "Hide after-call screen":
                return "Stops the screen that pops up after a call.";
            case "Anonymous search":
                return "Search numbers without leaving a trace.";
            case "GmsCore support (Truecaller)":
                return "Lets the app sign in and work without Google Play services.";
            case "Unlimited backup (Pixel XL)":
                return "Backs up photos at original quality, as a Pixel XL would.";
            case "Only real camera photos count as Camera":
                return "Keeps downloads and screenshots out of your Camera folder.";
            case "GmsCore support (Google Photos)":
                return "Lets the app sign in and work without Google Play services.";
            case "All codecs":
                return "Plays every video and audio format.";
            case "Skip license check":
                return "Skips the check that the Pro app was bought.";
            case "GmsCore support (MX Player Pro)":
                return "Lets the app sign in and work without Google Play services.";
            case "Remove ads (1DM)":
                return "Removes ads from 1DM.";
            case "Remove 1DM+ promotions":
                return "Hides the 1DM+ upgrade offers.";
            case "Rename to IDM+":
                return "Shows the app name as IDM+.";
            case "Remove telemetry (ChatGPT)":
                return "Stops crash reports, usage tracking and app events being sent.";
            case "Hide upgrade prompts (ChatGPT)":
                return "Hides Try Plus and trial pop-ups and upgrade banners.";
            case "Temporary chats by default (ChatGPT)":
                return "New chats start as temporary: not saved to history, not used for training.";
            case "Copy answers as plain text (ChatGPT)":
                return "Copied answers come without ** stars, # headings or link marks. Code is kept as is.";
            case "GmsCore support (ChatGPT)":
                return "Google sign-in and notifications through MicroG-RE instead of Google Play services.";
            case "Export chats as Markdown (ChatGPT)":
                return "Export as Markdown in every chat's ⋮ menu saves the chat as a .md file in Downloads.";
            case "Open links in your browser (ChatGPT)":
                return "Links open in your own browser app instead of ChatGPT's built-in tab.";
            case "Hide follow-up suggestions (ChatGPT)":
                return "Hides the suggested next questions under answers.";
            case "Hide ads (ChatGPT)":
                return "Hides the sponsored cards below answers and in search.";
            case "Remove ads (TrackChecker)":
                return "Removes ads from TrackChecker.";
            case "Remove ads (IMO)":
                return "Removes IMO's ads in chats, stories and after calls, and the pay-to-go-ad-free offer.";
            case "Allow screenshots (IMO)":
                return "Lets you take screenshots and record the screen everywhere in IMO, including protected chat media and profile photos.";
            case "Allow story recording during calls (IMO)":
                return "Lets you record and post a story while on a call.";
            case "Allow sending apps (IMO)":
                return "Shows the Apps option in the chat attachment menu.";
            case "Disappearing messages (IMO)":
                return "Turns on IMO's own disappearing-message option when you send.";
            case "Hide Premium on Me page (IMO)":
                return "Removes the paid Premium Member entry from the Me page.";
            case "Hide emoji suggestions (IMO)":
                return "Removes the row of emojis above the chat box, where one tap sends the emoji straight away.";
            case "Hide voice rooms tab (IMO)":
                return "Removes the voice rooms tab from IMO's top bar, leaving Chats and Contacts.";
            case "Spoof signature (IMO)":
                return "Makes IMO accept the patched app, so sign-in and notifications keep working.";
            case "Remove ads (ADM)":
                return "Removes ADM's ads and banners, and the Disable Ads and Telegram bars.";
            case "Enable premium features (Doc Scanner)":
                return "Unlocks Doc Scanner premium features.";
            case "Hide ads (Doc Scanner)":
                return "Removes ads from the app.";
            case "Declutter":
                return "Removes extra buttons and prompts to keep the screens clean.";
            case "GmsCore support (Doc Scanner)":
                return "Lets the app sign in and work without Google Play services.";
            case "Allow clone":
                return "Lets you install a second copy of the app.";
            case "Material You (Splitwise)":
                return "Colours the dark theme from your wallpaper.";
            case "Hide bottom bar tabs (Truecaller)":
                return "Removes tabs you do not use from the bottom bar.";
            case "Plain caller announcement (Truecaller)":
                return "Announces a caller without naming Truecaller.";
            case "Hide ads (Cricbuzz)":
                return "Removes ads from the app.";
            case "Backup doctor (Google Photos)":
                return "Lists what is not backed up and why.";
            case "Storage audit (Google Photos)":
                return "Shows what in your library is free and what uses your storage.";
            case "Clean shares (Google Photos)":
                return "Removes location and camera details from photos you share.";
            case "Removable storage (Google Photos)":
                return "Keeps SD card and USB photos out of backup unless you switch it on.";
            // Lynx's own apps (Amazon Shopping, the Pinkfong games, Video Converter, the piano games), not in upstream.
            case "Remove ads":
                return "Hides sponsored products and ad banners on Amazon's pages.";
            case "Price history card":
                return "Adds a card to product pages with the lowest, average and highest price and a price chart.";
            case "Dark mode":
                return "Amazon follows your phone's dark mode, pages and bottom bar included.";
            case "Disable video autoplay":
                return "Stops videos in Amazon's pages from starting on their own.";
            case "Disable search suggestions tracking":
                return "Stops search keypresses from being sent along with the suggestion requests.";
            case "Open links in browser":
                return "Opens links to other sites in your browser instead of inside Amazon.";
            case "Hide Alexa for Shopping tab":
                return "Removes the Alexa for Shopping tab from the bottom bar.";
            case "Fix Amazon manifest conflicts":
                return "Lets other Amazon apps stay installed next to the patched one.";
            case "Hide ads (Pinkfong)":
                return "Removes the ads in Pinkfong and Baby Shark games.";
            case "Skip rewarded ads (Pinkfong)":
                return "Gives the reward of a watch-a-video button straight away, without playing an ad.";
            case "Hide ads (Video Converter)":
                return "Removes Video Converter's ads.";
            case "Skip rewarded ads (Video Converter)":
                return "Gives the unlock of a watch-an-ad button straight away, without playing an ad.";
            case "Hide ads (Piano Tiles 2)":
                return "Removes the full-screen ads in Piano Tiles 2.";
            case "Skip rewarded ads (Piano Tiles 2)":
                return "Gives the reward of a watch-a-video offer straight away, without playing an ad.";
            case "Hide ads (piano games)":
                return "Removes the banner, full-screen, app-open and native ads in the piano games.";
            case "Skip rewarded ads (piano games)":
                return "Gives the reward of a watch-a-video offer straight away, without playing an ad.";
            default:
                return "";
        }
    }
}

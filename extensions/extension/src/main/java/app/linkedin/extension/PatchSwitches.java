package app.linkedin.extension;

/**
 * Which switch rows belong to which patch, so Patch status can say whether a patch that is in the app is switched
 * on or off right now. A patch with no switch here is always working once applied.
 */
final class PatchSwitches {
    private PatchSwitches() {}

    /** The title of the patch's switch row, or null when it has no switch. */
    static String host(String patch) {
        switch (patch) {
            case "AMOLED black (Splitwise)":
                return "AMOLED black";
            case "Hide after-call screen":
                return "Hide after-call screen";
            case "Anonymous profile viewing":
                return "Anonymous profile viewing";
            case "Anonymous search":
                return "Anonymous search";
            case "Unlimited backup (Pixel XL)":
                return "Unlimited backup (Pixel XL)";
            case "Hide emoji suggestions (IMO)":
                return "Hide emoji suggestions";
            case "Hide voice rooms tab (IMO)":
                return "Hide voice rooms tab";
            case "Allow screenshots (IMO)":
                return "Allow screenshots";
            case "Allow story recording during calls (IMO)":
                return "Allow story recording during calls";
            case "Allow sending apps (IMO)":
                return "Allow sending apps";
            case "Disappearing messages (IMO)":
                return "Disappearing messages";
            case "Hide Premium on Me page (IMO)":
                return "Hide Premium on Me page";
            case "Only real camera photos count as Camera":
                return "Only real camera photos count as Camera";
            // Lynx's own apps: the Amazon price history card is the one patch with a switch.
            case "Price history card":
                return "Price history card";
            default:
                return null;
        }
    }
}

-- German maps for Azeroth HD Map.
-- Core with map-language support (AHD_LANG_SUPPORT): nothing to do here, the core picks
-- the German art when the map language is German (Auto on a German client).
-- Older core: this pack is a style of its own, "HD DE" (map's Style button, or /ahd style HD_DE).
-- On a German client we switch the English "hd" style to it once, the first time this pack loads.
local STYLE = "HD_DE"
local f = CreateFrame("Frame")
f:RegisterEvent("PLAYER_LOGIN")
f:SetScript("OnEvent", function()
    AzerothHDMapDEDB = AzerothHDMapDEDB or {}
    local db = AzerothHDMapDB
    if AHD_LANG_SUPPORT or not db or AzerothHDMapDEDB.autoPicked then return end
    AzerothHDMapDEDB.autoPicked = true
    if GetLocale() == "deDE" and (db.style == nil or db.style == "hd") then
        db.style, db.lastStyle = STYLE, STYLE
        local btn = _G.AzerothHDMapStyleButton
        if btn and btn.Update then btn:Update() end
        print("|cff33ccffAzerothHDMap|r : deutsche Karten aktiviert (Schaltfläche 'Style' auf der Karte, oder /ahd style hd für die englischen Karten).")
    end
end)

"""Exercise saved settings and both ways to open the UI after ADDON_LOADED."""
from pathlib import Path
from lupa.lua51 import LuaRuntime

ROOT = Path(__file__).resolve().parent.parent
for folder in ("EasyThreat", "easythreat", "EASYTHREAT"):
    lua = LuaRuntime()
    lua.execute((ROOT / "tests/wow_mock.lua").read_text())
    for name in (ROOT / "EasyThreat.toc").read_text().splitlines():
        if name.endswith(".lua"):
            lua.execute((ROOT / name).read_text(), name="@" + folder + "/" + name)
    lua.globals().folder = folder
    lua.execute("""
    local E=EasyThreat
    Mock.units={player={name="Caster",guid="0xEA01",class="MAGE",player=true}}
    Mock.Event("ADDON_LOADED","EasyThreatExtra")
    assert(E.minimapButton and not E.db and not E.window)
    EasyThreatDB={minimapAngle=123}
    Mock.Event("ADDON_LOADED",folder)
    assert(E.db and E.window,folder .. ": startup failed")
    assert(E.db==EasyThreatDB and E.db.minimapAngle==123)
    Mock.Click(E.minimapButton)
    assert(E.window:IsShown() and E.window.page=="roles")
    E.window:Hide()
    SlashCmdList.EASYTHREAT("")
    assert(E.window:IsShown() and E.window.page=="roles")
    """)
    print("PASS:", folder, "settings, minimap left-click and /et")

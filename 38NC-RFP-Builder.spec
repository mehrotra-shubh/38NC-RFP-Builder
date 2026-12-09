# PyInstaller build file for 38NC RFP Builder.
# Windows:  pyinstaller 38NC-RFP-Builder.spec   -> dist/38NC RFP Builder/38NC RFP Builder.exe
# macOS:    pyinstaller 38NC-RFP-Builder.spec   -> dist/38NC RFP Builder.app
import sys
from PyInstaller.utils.hooks import collect_data_files

datas = [("assets/icon.png", "assets"), ("assets/icon.ico", "assets"), ("assets/logo_full.png", "assets")]
datas += collect_data_files("customtkinter")

a = Analysis(
    ["rfp_builder/__main__.py"],
    pathex=["."],
    datas=datas,
    hiddenimports=["keyring.backends", "PIL._tkinter_finder"],
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="38NC RFP Builder",
    console=False,
    icon="assets/icon.ico" if sys.platform == "win32" else "assets/icon.icns",
)
coll = COLLECT(exe, a.binaries, a.datas, name="38NC RFP Builder")

if sys.platform == "darwin":
    app = BUNDLE(
        coll,
        name="38NC RFP Builder.app",
        icon="assets/icon.icns",
        bundle_identifier="com.38nconnections.rfpbuilder",
        info_plist={"CFBundleShortVersionString": "1.0.0", "NSHighResolutionCapable": True},
    )

import time
import subprocess
from sikuli import *

# -----------------------------
# 1. LAUNCH ZENIT EXE
# -----------------------------
zenit_path = r"C:\Program Files (x86)\GaiaApp\Zenit48\Zenit.exe"
subprocess.Popen(zenit_path)

wait(4)   # wait for Zenit to load

# Optional: focus Zenit window (Sikuli handles most cases automatically)
wait(1)

# -----------------------------
# 2. CLICK: Fil menu
# -----------------------------
#wait("FilMenu.png", 10)
#click("FilMenu.png")
#wait(1)

#hover("FilMenu.png")
#wait(0.5)

# -----------------------------
# 3. CLICK: Ny Kunde
# -----------------------------
wait("NyKundeMenu.png", 10)

# Define region where the NY KUNDE tile should appear
#topmenu = Region(0,0,1200,200)

# Click top menu
click("NyKundeMenu.png")
wait(2)




#click("NyKundeTile.png")
wait(2)

# -----------------------------
# 4. SELECT Kundetype dropdown
# -----------------------------
wait("KundetypeDropdown.png", 10)
click("KundetypeDropdown.png")
wait(1)

# -----------------------------
# 5. SELECT Person
# -----------------------------
wait("PersonOption.png", 10)
click("PersonOption.png")
wait(1)

# 1. Click Fødselsnr/TIN field
wait("FodselsnrField.png", 10)
click("FodselsnrField.png")

# 2. Type the value
type("30032699967")   # example personnummer

# 3. Click the correct Norge dropdown
wait("NorgeLink.png", 10)
click("NorgeLink.png")

wait("HentCheckbox.png", 10)
click("HentCheckbox.png")

# -----------------------------
# 6. CLICK: Neste steg
# -----------------------------
wait("NextStep.png", 10)
click("NextStep.png")
wait(5)
wait("Fornavn.png", 10)
click("Fornavn.png")

# 2. Type the value
type("Radhe")
wait("Etternavn.png", 10)
click("Etternavn.png")

# 2. Type the value
type("Radhe")
wait("LandDropdown.png", 10)
click("LandDropdown.png")
wait(1)
wait("LandCountry.png", 10)
click("LandCountry.png")
wait(2)
wait("YesClick.png", 10)
click("YesClick.png")
wait(2)
handlee = "center_scroll_handle.png"

for i in range(1):
    if exists(handlee, 3):
        m = getLastMatch()
        safe_bottom = Location(m.getX(), Screen().getBounds().height - 100)
        dragDrop(m, safe_bottom)
        wait(0.4)
    else:
        print("Inner scroll handle not found")
        break
wait(2)

wait("LegiLandDropdown.png", 10)
click("LegiLandDropdown.png")
wait(2)
wait("LandCountry.png", 10)
click("LandCountry.png")
wait(2)

wait("NextStep.png", 10)
click("NextStep.png")
wait(2)
wait("AddressLanddropdown.png", 10)
click("AddressLanddropdown.png")
wait(2)
wait("Oman.png", 10)
click("Oman.png")
wait(2)
wait("Address3.png", 10)
click("Address3.png")

# 2. Type the value
type("address3 norway")
wait(2)
wait("NextStep.png", 10)
click("NextStep.png")
wait(4)
wait("NeiButton.png", 10)
click("NeiButton.png")
wait(2)
wait("Utlecheckbox.png", 10)
click("Utlecheckbox.png")
wait(2)
handle1 = "handlee.png"
for i in range(1):
    if exists(handle, 3):
        m = getLastMatch()
        safe_bottom = Location(m.getX(), Screen().getBounds().height - 100)
        dragDrop(m, safe_bottom)
        wait(0.4)
    else:
        print("Inner scroll handle not found")
        break
wait(2)
wait("Annet.png", 10)
click("Annet.png")
wait(2)
popup("✅ Zenit Sikuli automation completed successfully!")

"1775028702614.png"
"1775030699350.png"
"1775037032093.png"
"1775037085004.png"
"1775038091953.png"
"1775039220589.png"
"1775039299186.png"
"1775039370743.png"
"1775039534615.png"
"1775039580029.png"
"1775039951872.png"
"1775040439533.png"
"1775044523413.png"
"1775200590825.png"
"1775212117759.png"
"1775209739142.png"
"1775210267777.png"
"1775207853890.png"
"1775457196594.png"
"1775459371942.png"
"1775457799739.png"
"1775459483505.png"
"1775458803842.png"



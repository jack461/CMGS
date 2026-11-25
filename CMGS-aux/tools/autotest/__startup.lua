-- CMGS-autotest : start the auxiliary script CMGS-auxiliary.eel at each start of REAPER.
-- It talks with the CMGS plugins, and reads the instructions of the automatic tests (REAPER/CMGS-run.txt, written by
-- cmgs_test.sh ; see CMGS-aux/tools/autotest/README.md ; nothing happens without this file).
-- Install : cmgs_test.sh --install (writes this file into REAPER/Scripts with the path of the script), or copy it there
-- (merge it with an existing __startup.lua) and set the path below.
local aux = "@AUX@"
local f = io.open(aux, "r")
if f then
  f:close()
  local id = reaper.AddRemoveReaScript(true, 0, aux, true)
  if id and id ~= 0 then reaper.Main_OnCommand(id, 0) end
else
  reaper.ShowConsoleMsg("CMGS __startup.lua : " .. aux .. " not found\n")
end

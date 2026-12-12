-- CMGS : starts the auxiliary script CMGS-auxiliary.eel each time REAPER starts.
-- REAPER runs Scripts/__startup.lua at its start ; add to that file (create it if needed) these three lines
-- (general manual of CMGS, § 4.5.1) :
--   do local f = reaper.GetResourcePath()
--     .. "/Data/CMGS-data/CMGS-startup.lua"
--   if reaper.file_exists(f) then dofile(f) end end
-- The script is looked for where ReaPack installs it, then where a manual install puts it ; only the first one found
-- is started, so that two copies never run together.
local sep = package.config:sub(1, 1) -- "\" on Windows, "/" elsewhere : the path must be written as REAPER writes it
local res = reaper.GetResourcePath()
local places = {
  res .. sep .. "Scripts" .. sep .. "CMGS-effects" .. sep .. "CMGS-auxiliary.eel", -- installed by ReaPack
  res .. sep .. "Scripts" .. sep .. "CMGS-auxiliary.eel",                          -- installed by hand
}
for _, p in ipairs(places) do
  if reaper.file_exists(p) then
    local id = reaper.AddRemoveReaScript(true, 0, p, true) -- the action of the script (declared if it was not)
    if id and id ~= 0 then reaper.Main_OnCommand(id, 0) end
    return
  end
end
reaper.ShowConsoleMsg("CMGS-startup.lua : CMGS-auxiliary.eel found neither in Scripts/CMGS-effects nor in Scripts\n")

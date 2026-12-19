-- FiFTyz, step 0 (2026-12-20) : runs the series of FiFTyz-Step0.jsfx and writes its results in a text file (see
-- fz_step0.sh, which starts REAPER with this script). A new project, one track of 64 channels, the master muted.
local dir = debug.getinfo(1, "S").source:match("^@(.*/)")
local out = os.getenv("FZ_OUT") or (dir .. "results.txt")
local function quit(msg)
  local f = io.open(out, "a"); f:write(msg, "\n"); f:close()
  reaper.Main_SaveProjectEx(0, os.getenv("FZ_PRJ") or "/tmp/fz-step0.RPP", 0)
  reaper.Main_OnCommand(40004, 0) -- File : Quit REAPER
end
io.open(out, "w"):close()
reaper.SetMediaTrackInfo_Value(reaper.GetMasterTrack(0), "B_MUTE", 1)
reaper.InsertTrackAtIndex(0, false)
local tr = reaper.GetTrack(0, 0)
reaper.SetMediaTrackInfo_Value(tr, "I_NCHAN", 64)
reaper.gmem_attach("FiFTyz_Step0")
reaper.gmem_write(0, 0)
local fx = reaper.TrackFX_AddByName(tr, "JS:FiFTyz-step0/FiFTyz-Step0.jsfx", false, 1)
if fx < 0 then quit("ERROR the effect is not found"); return end
if not os.getenv("FZ_NOGUI") then reaper.TrackFX_Show(tr, fx, 3) end
local t0 = reaper.time_precise()
local started = false
local chain = { [0] = "Direct", "Vocoder", "Random", "-", "MDCT" }
local stag = { [0] = "Together", "By input", "Spread" }
local function wait()
  local t = reaper.time_precise() - t0
  if not started and t > 3 then
    started = true
    reaper.TrackFX_SetParam(tr, fx, 10, 1) -- the slider "Series"
  end
  if started and reaper.gmem_read(0) == 2 then
    local f = io.open(out, "a")
    local g = reaper.gmem_read
    f:write(string.format("%d Hz, blocks of %d, REAPER %s, %s\n", g(2), g(3), reaper.GetAppVersion(), os.date("%Y-%m-%d %H:%M")))
    f:write("window in out chain    loops  take  frames   partials |  core  peak |  fft  bins  wind  part  smpl | over  error   sine   rest\n")
    for i = 0, g(1) - 1 do
      local r, c = 16 + 16 * i, 1040 + 8 * i
      f:write(string.format("%6d %2d %3d %-8s %-6s %-5s %-8s %8d | %5.1f %5.1f | %4.1f %5.1f %5.1f %5.1f %5.1f | %4d %6.1f %6.2f %6.1f\n",
        1024 << math.floor(g(c)), g(c + 1), g(c + 2), chain[math.floor(g(c + 3))], g(c + 7) == 1 and "Native" or "EEL2", g(c + 4) == 1 and "Bands" or "Copy",
        stag[math.floor(g(c + 5))], g(c + 6), g(r), g(r + 1), g(r + 2), g(r + 3), g(r + 4), g(r + 5), g(r + 6), g(r + 7),
        g(r + 8), g(r + 9), g(r + 10)))
    end
    f:close()
    quit("END")
    return
  end
  if t > 120 then quit(string.format("ERROR timeout, state %g, row %g", reaper.gmem_read(0), reaper.gmem_read(4))); return end
  reaper.defer(wait)
end
wait()

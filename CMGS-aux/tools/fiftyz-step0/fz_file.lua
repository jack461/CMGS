-- FiFTyz, step 0 (2026-12-20) : the cost of a long file (see fz_step0.sh, FZ_TEST=file)
local out = os.getenv("FZ_OUT")
local function quit(msg)
  local f = io.open(out, "a"); f:write(msg, "\n"); f:close()
  reaper.Main_SaveProjectEx(0, os.getenv("FZ_PRJ"), 0)
  reaper.Main_OnCommand(40004, 0)
end
io.open(out, "w"):close()
reaper.InsertTrackAtIndex(0, false)
local tr = reaper.GetTrack(0, 0)
reaper.gmem_attach("FiFTyz_Step0")
local path = os.getenv("FZ_WAV")
reaper.gmem_write(100, #path)
for i = 1, #path do reaper.gmem_write(100 + i, path:byte(i)) end
reaper.gmem_write(0, 0)
local fx = reaper.TrackFX_AddByName(tr, "JS:FiFTyz-step0/FiFTyz-File.jsfx", false, 1)
if fx < 0 then quit("ERROR the effect is not found"); return end
reaper.TrackFX_Show(tr, fx, 3)
local t0, go = reaper.time_precise(), false
local function wait()
  local t, g = reaper.time_precise() - t0, reaper.gmem_read
  if not go and t > 2 then go = true; reaper.gmem_write(0, 1) end
  if go and g(0) == 2 then
    local f = io.open(out, "a")
    local sec = g(21) / math.max(1, g(18))
    f:write(string.format("state %g ; memory available %.0f words ; file : %d channels, %d Hz, %.1f s in memory (of %.1f s)\n",
      g(27), g(16), g(17), g(18), sec, g(19) / math.max(1, g(18))))
    f:write(string.format("1 reading           %7.3f s   (%.0f x real time)\n", g(20), sec / g(20)))
    f:write(string.format("2 analysis re, im   %7.3f s   (%.0f x real time, %.1f us per frame of one channel, %d frames)\n", g(23), sec / g(23), 1e6 * g(23) / g(22), g(22)))
    f:write(string.format("3 analysis a, f, p  %7.3f s   (%.0f x real time, %.1f us per frame)\n", g(24), sec / g(24), 1e6 * g(24) / g(22)))
    local fr = g(18) / 1024
    f:write(string.format("4 head on spectra   %7.1f us per frame : %.2f %% of a core per head and channel\n", 1e6 * g(25), 100 * g(25) * fr))
    f:write(string.format("5 head on the sound %7.1f us per frame : %.2f %% of a core per head and channel\n", 1e6 * g(26), 100 * g(26) * fr))
    f:close(); quit("END"); return
  end
  if t > 90 then quit("ERROR timeout, state " .. g(0)); return end
  reaper.defer(wait)
end
wait()

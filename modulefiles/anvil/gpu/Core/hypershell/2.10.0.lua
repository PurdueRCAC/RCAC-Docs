local appname = "hypershell"
local version = "2.10.0"
local appsdir = "/apps/anvil/external/apps"
local modroot = pathJoin(appsdir, appname, version)

whatis("Name: HyperShell")
whatis("Version: " .. version)
whatis([[Description:
A cross-platform, high-throughput computing utility for processing
shell commands over a distributed, asynchronous queue.]])

-- xalt breaks argparse.py
-- PYTHONPATH has to be purged
if isloaded("xalt") then
	unload("xalt")
	LmodMessage("lmod: xalt was automatically unloaded")
end

prepend_path("PATH", pathJoin(modroot, "bin"))
prepend_path("MANPATH", pathJoin(modroot, "share", "man"))
prepend_path("HYPERSHELL_PYTHONPATH", pathJoin(modroot, "frozen-python.path"))

-- Shell completion. Lmod before 8.7.65 drops `complete` from source_sh and
-- doesn't export FPATH under zsh, so there we source on load instead.
local bashcomp = pathJoin(modroot, "share", "bash_completion.d", "hs")
local zshfunc = pathJoin(modroot, "share", "zsh", "site-functions")
local modern = convertToCanonical(LmodVersion()) >= convertToCanonical("8.7.65")
if myShellName() == "bash" then
	if modern then
		source_sh("bash", bashcomp)
	else
		execute({ cmd = "source " .. bashcomp, modeA = { "load" } })
	end
elseif myShellName() == "zsh" then
	if modern then
		prepend_path("FPATH", zshfunc)
		execute({ cmd = "autoload -Uz compinit && compinit", modeA = { "load" } })
	else
		execute({ cmd = "fpath=(" .. zshfunc .. " $fpath) && autoload -Uz compinit && compinit", modeA = { "load" } })
	end
end

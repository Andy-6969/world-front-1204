# Redraw the entry: compose out/page.html, screenshot it in headless Chrome at 2x, shrink to 1024 px.
param([string]$Target = "entry.png")
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
$chromeExe = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$html = Join-Path $repo "out\page.html"
$shot = Join-Path $repo "out\shot-2x.png"
python (Join-Path $PSScriptRoot "page.py")
if ($LASTEXITCODE -ne 0) { throw "page.py failed" }
$flags = @("--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
    "--user-data-dir=`"$(Join-Path $env:TEMP 'front-1204-profile')`"", "--force-device-scale-factor=2",
    "--window-size=1024,1024", "--virtual-time-budget=2000", "--screenshot=`"$shot`"",
    "`"$([Uri]::new($html).AbsoluteUri)`"")
$run = Start-Process -FilePath $chromeExe -ArgumentList $flags -WindowStyle Hidden -Wait -PassThru
if ($run.ExitCode -ne 0) { throw "Chrome screenshot failed" }
$dest = if ([IO.Path]::IsPathRooted($Target)) { $Target } else { Join-Path $repo $Target }
python (Join-Path $PSScriptRoot "export.py") $shot $dest
if ($LASTEXITCODE -ne 0) { throw "export.py failed" }

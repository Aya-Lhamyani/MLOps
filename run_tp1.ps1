$ErrorActionPreference = 'Stop'
function Run($cmd) { & python @cmd; if ($LASTEXITCODE -ne 0) { throw "Echec : python $cmd" } }

Run @('donnees.py')
foreach ($p in '100 4','200 8','300 12','500 16','600 24') {
    $a = $p.Split()
    Run @('src/train.py', $a[0], $a[1])
}
Run @('src/register_auto.py')
Run @('src/predict.py')
Write-Host 'TP1 termine - consultez http://127.0.0.1:5000'

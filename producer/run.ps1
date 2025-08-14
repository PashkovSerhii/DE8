# producer/run.ps1

# Отримати абсолютний шлях до ..\data (Windows синтаксис)
$projectRoot = Resolve-Path "$PSScriptRoot\.."
$dataPath = Join-Path $projectRoot "data"
if (-not (Test-Path $dataPath)) {
    Write-Error "Data folder not found: $dataPath"
    exit 1
}
# Додаємо ":ro" якщо потрібен "read-only"
docker run --rm --network kafka-tweets_default -v "${dataPath}:/data:ro" tweet-producer
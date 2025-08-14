# consumer/run.ps1

$outputPath = Resolve-Path "$PSScriptRoot\output"
if (-not (Test-Path $outputPath)) {
    New-Item -ItemType Directory -Path $outputPath | Out-Null
}
docker run --rm --network kafka-tweets_default -v "${outputPath}:/output" tweet-consumer
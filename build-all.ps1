# start-all.ps1

Write-Host "=== [1/5] Building producer and consumer images ==="
Push-Location producer
./build.ps1
Pop-Location
Push-Location consumer
./build.ps1
Pop-Location

Write-Host ""
Write-Host "=== [2/5] Starting Kafka and Zookeeper using docker-compose ==="
docker-compose up -d zookeeper kafka

# Wait for Kafka to become available (simple sleep for 20 seconds)
Write-Host ""
Write-Host "Waiting 20 seconds for Kafka to initialize..."
Start-Sleep -Seconds 20

Write-Host ""
Write-Host "=== [3/5] Starting producer (tweet stream to Kafka) ==="
Push-Location producer
Start-Process powershell -Wait -ArgumentList "-NoExit", "-Command", "./run.ps1"
Pop-Location

Start-Sleep -Seconds 2

Write-Host ""
Write-Host "=== [4/5] Starting consumer (reading and saving tweets) ==="
Push-Location consumer
Start-Process powershell -Wait -ArgumentList "-NoExit", "-Command", "./run.ps1"
Pop-Location

Write-Host ""
Write-Host "=== [5/5] All services started! ==="
Write-Host "    ! Please manually stop producer and consumer by closing their windows, or stop containers via Docker Desktop."
Write-Host ""
Write-Host "You can check the status with: docker ps"
Write-Host "Producer and consumer are running."
$exclude = @("venv", "bot_dados_climaticos.zip")
$files = Get-ChildItem -Path . -Exclude $exclude
Compress-Archive -Path $files -DestinationPath "bot_dados_climaticos.zip" -Force
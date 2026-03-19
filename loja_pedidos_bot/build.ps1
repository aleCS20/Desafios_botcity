$exclude = @("venv", "loja_pedidos_bot.zip")
$files = Get-ChildItem -Path . -Exclude $exclude
Compress-Archive -Path $files -DestinationPath "loja_pedidos_bot.zip" -Force
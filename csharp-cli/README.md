C# Echo CLI
=================

Small .NET 7 console app that echoes text input.

How it works:
- If you pass command-line arguments, it prints them joined by spaces.
- Otherwise it reads from standard input until EOF and prints what it reads.


Run (requires .NET 9 SDK installed):

PowerShell examples:

dotnet run --project .\csharp-cli -- hello world

"Hello from stdin" | dotnet run --project .\csharp-cli

Build a self-contained executable (optional):

dotnet publish -c Release -r win-x64 --self-contained false /p:PublishSingleFile=true -o publish

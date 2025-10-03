# CSharpEcho (simple CLI)

This repository contains a minimal .NET 9 console application `csharp-cli` that echoes text input.

How it works

- If you pass command-line arguments, they are joined with spaces and printed.
- Otherwise the app reads from standard input until EOF and prints the input.

Run locally (requires .NET 9 SDK)

PowerShell examples:

dotnet run --project .\csharp-cli -- hello world

"Hello from stdin" | dotnet run --project .\csharp-cli

Run tests

dotnet test .\csharp-cli\CSharpEcho.Tests.csproj

Files

- `csharp-cli/` — C# project and tests


using System;
using System.IO;

public static class Program
{
    // Public runner so tests can call into the logic with injected streams.
    public static int Run(string[] args, TextReader input, TextWriter output)
    {
        if (args.Length > 0)
        {
            output.WriteLine(string.Join(" ", args));
            return 0;
        }

        string? stdin = input.ReadToEnd();
        if (!string.IsNullOrEmpty(stdin))
        {
            output.Write(stdin);
            return 0;
        }

        output.WriteLine();
        return 0;
    }

    static int Main(string[] args)
    {
        return Run(args, Console.In, Console.Out);
    }
}

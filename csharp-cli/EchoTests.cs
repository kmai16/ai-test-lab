using System;
using System.IO;
using Xunit;

public class EchoTests
{
    [Fact]
    public void Run_PrintsArgs_WhenArgumentsProvided()
    {
        var sw = new StringWriter();
        int rc = Program.Run(new[] { "hello", "world" }, Console.In, sw);
        Assert.Equal(0, rc);
    Assert.Equal("hello world" + Environment.NewLine, sw.ToString());
    }

    [Fact]
    public void Run_PrintsStdin_WhenNoArgs()
    {
        var input = new StringReader("from stdin\n");
        var sw = new StringWriter();
        int rc = Program.Run(Array.Empty<string>(), input, sw);
        Assert.Equal(0, rc);
        Assert.Equal("from stdin\n", sw.ToString());
    }
}

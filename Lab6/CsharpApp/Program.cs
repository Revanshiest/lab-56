using System;
using System.Diagnostics;

class Program
{
    static void Main()
    {
        Console.Write("HighBP(0, 1): ");
        string highBP = Console.ReadLine();

        Console.Write("HighChol(0, 1): ");
        string highChol = Console.ReadLine();

        Console.Write("GenHlth(1-5): ");
        string genHlth = Console.ReadLine();

        Console.Write("DiffWalk(0, 1): ");
        string diffWalk = Console.ReadLine();

        Console.Write("BMICat(0-5): ");
        string bmiCat = Console.ReadLine();

        ProcessStartInfo start =
            new ProcessStartInfo();

        start.FileName = "python";

        start.Arguments =
            $"../../../../pipeline.py " +
            $"{highBP} " +
            $"{highChol} " +
            $"{genHlth} " +
            $"{diffWalk} " +
            $"{bmiCat}";

        start.UseShellExecute = false;

        start.RedirectStandardOutput = true;

        start.RedirectStandardError = true;

        start.CreateNoWindow = true;

        Process process = Process.Start(start);

        string output = process.StandardOutput.ReadToEnd();

        string error = process.StandardError.ReadToEnd();

        process.WaitForExit();

        if (!string.IsNullOrEmpty(error))
        {
            Console.WriteLine("ERROR:");
            Console.WriteLine(error);
        }
        else
        {
            Console.WriteLine("RESULT:");
            Console.WriteLine(output);
        }
    }
}
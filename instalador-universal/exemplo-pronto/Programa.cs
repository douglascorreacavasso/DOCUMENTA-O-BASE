using System;
using System.IO;

internal static class Programa
{
    public static int Main(string[] args)
    {
        string root = AppDomain.CurrentDomain.BaseDirectory;
        string dados = Path.Combine(root, "dados.txt");
        string versao = Path.Combine(root, "versao.txt");
        if (!File.Exists(dados) || File.ReadAllText(dados).Trim() != "payload-nativo-v1")
            return 11;
        if (Array.IndexOf(args, "--aguardar") >= 0)
        {
            System.Threading.Thread.Sleep(60000);
            return 0;
        }
        if (!File.Exists(versao) || File.ReadAllText(versao).Trim() != "1.0.0")
            return 12;
        Console.WriteLine("PASS: build proprio e arquivos auxiliares acessiveis");
        return 0;
    }
}
